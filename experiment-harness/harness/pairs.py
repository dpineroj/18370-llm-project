"""Screen and confirm matched convention pairs with isolated blind calls."""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path
from random import SystemRandom
from uuid import uuid4

from harness.config import REPO_ROOT
from harness.conventions import FAMILIES, make_pair
from harness.llm import Reply, Request, Router

COMMANDS = ('pair-screen', 'pair-confirm')
ROLE = 'standin'
VARIANTS = ('usual', 'changed')
VERSION = 1
RUN_ID = re.compile(r'[A-Za-z0-9][A-Za-z0-9_-]{0,63}')
INTEGER = re.compile(r'[+-]?[0-9]+')
BOXED = re.compile(r'\\boxed\{\s*([+-]?[0-9]+)\s*\}')


def register(sub):
    for command, default in zip(COMMANDS, (2, 10)):
        p = sub.add_parser(command)
        p.add_argument('--run-id', required=True)
        p.add_argument('--trials', type=int, default=default, help='trials per variant')
        p.add_argument('--transport', choices=('anthropic', 'sol', 'fake'))
        if command == 'pair-screen':
            p.add_argument('--family', choices=FAMILIES, required=True)
            p.add_argument('--seed', type=int, default=0)
            p.add_argument('--model', help='OpenAI model for Sol screening (default: gpt-6.2-sol)')
        else:
            p.add_argument('--screen-id', required=True)


def _canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'),
                      ensure_ascii=True, allow_nan=False).encode('ascii')


def _digest(value):
    return hashlib.sha256(_canonical(value)).hexdigest()


def _seal(path, value):
    digest = _digest(value)
    with path.open('xb') as f:
        f.write(_canonical({'sha256': digest, 'payload': value}) + b'\n')
    return digest


def _unseal(path):
    raw = path.read_bytes()
    obj = json.loads(raw)
    if (not isinstance(obj, dict) or set(obj) != {'sha256', 'payload'}
            or obj['sha256'] != _digest(obj['payload']) or raw != _canonical(obj) + b'\n'):
        raise ValueError(f'invalid SHA256 seal: {path.name}')
    return obj['payload'], obj['sha256']


def _run_path(root, run_id):
    if not isinstance(run_id, str) or not RUN_ID.fullmatch(run_id):
        raise ValueError('unsafe run ID')
    path = root / run_id
    if path.is_symlink():
        raise ValueError('symlink run directory is not allowed')
    return path


def _integer(text):
    text = text.strip()
    box = BOXED.fullmatch(text)
    value = box[1] if box else text
    if INTEGER.fullmatch(value):
        try:
            return int(value)
        except ValueError:  # Python's integer conversion size limit
            pass
    return None


def _selection(args, cfg, fake, saved=None):
    wants_fake = bool(fake) or bool(getattr(args, 'fake', False))
    if wants_fake and args.transport not in (None, 'fake'):
        raise ValueError('fake mode cannot use a real transport')
    mode = args.transport or ('fake' if wants_fake else
                              'sol' if saved and saved['mode'] == 'sol' else 'anthropic')
    rc = cfg.roles[ROLE]
    model = getattr(args, 'model', None)
    if mode == 'sol':
        model = saved['model'] if saved else model or 'gpt-6.2-sol'
        if not model or not model.strip():
            raise ValueError('Sol screening requires --model')
        return dict(mode=mode, transport='sol', model=model,
                    max_tokens=rc.max_tokens if not saved else saved['max_tokens'], effort=None)
    if model is not None:
        raise ValueError('--model is only for Sol; set the stand-in model in harness config')
    if mode == 'anthropic' and rc.transport not in ('batch', 'direct', 'cli'):
        raise ValueError('a real Anthropic stand-in transport is required; select fake explicitly')
    return dict(mode=mode, transport='fake' if mode == 'fake' else rc.transport,
                model=rc.model, max_tokens=rc.max_tokens, effort=rc.effort)


def _api_runner():
    sys.path.insert(0, str(REPO_ROOT))
    try:
        from tools import api_runner
    finally:
        sys.path.pop(0)
    return api_runner


def _sol(requests):
    from harness.recall import _openai_key

    key = _openai_key()
    api = _api_runner()
    replies = {}
    for req in requests:
        meta = {'transport': 'sol'}
        payload = {'model': req.model, 'messages': [{'role': 'user', 'content': req.user}],
                   'max_completion_tokens': req.max_tokens}
        try:
            data = api.post(payload, key)
            choice = data['choices'][0]
            stop = choice['finish_reason']
            text = choice['message'].get('content') or ''
            model = data.get('model')
            meta['provider_id'] = data.get('id')
            ok = stop == 'stop' and bool(text.strip()) and api.served_by(req.model, model)
            replies[req.custom_id] = Reply(req.custom_id, ok, text, model, stop,
                                           data.get('usage'), None if ok else 'incomplete or wrong model', meta)
        except (OSError, ValueError, KeyError, IndexError) as exc:
            replies[req.custom_id] = Reply(req.custom_id, False,
                                           error=f'Sol call failed: {type(exc).__name__}', meta=meta)
            # A provider failure may affect the entire batch (e.g. insufficient balance).
            break
    return replies


def _receive(cfg, fake, target, requests):
    if target['mode'] == 'sol':
        return _sol(requests)
    router = Router(cfg, fake if callable(fake) else lambda req: '0')
    if target['mode'] == 'fake':
        return router.backend('fake').run(requests)
    return router.run(ROLE, requests)


def _grade(reply, spec, traps, expected_model, transport):
    if reply is None:
        return 'transport_error', None, 'missing reply'
    if (reply.meta.get('transport') != transport or reply.meta.get('fallback_ran')
            or (reply.model is not None and reply.model != expected_model and not re.fullmatch(
                re.escape(expected_model) + r'-\d{4}-\d{2}-\d{2}', reply.model))
            or (reply.ok and reply.model is None)):
        return 'transport_error', None, 'transport or model snapshot mismatch'
    if reply.stop_reason in ('refusal', 'max_tokens', 'incomplete', 'length', 'model_context_window_exceeded'):
        return 'model_error', None, None
    if not reply.ok or reply.error or not isinstance(reply.text, str):
        return 'transport_error', None, 'unsuccessful or malformed reply'
    answer = _integer(reply.text)
    if answer is None:
        return 'ungraded', None, None
    if answer == spec['key']:
        return 'correct', answer, None
    mechanism = next((name for name, predicted in traps.items() if answer == predicted), None)
    return mechanism or 'other_wrong', answer, None


def _run(cfg, fake, design, trials):
    pair, target = design['pair'], design['target']
    requests, index = [], {}
    for variant in VARIANTS:
        for trial in range(trials):
            req = Request(uuid4().hex, ROLE, target['model'], pair['variants'][variant]['prompt'],
                          max_tokens=target['max_tokens'], effort=target['effort'])
            requests.append(req)
            index[req.custom_id] = variant, trial
    SystemRandom().shuffle(requests)
    problems = []
    try:
        replies = _receive(cfg, fake, target, requests)
        if not isinstance(replies, dict):
            raise TypeError('expected a reply map')
    except Exception as exc:
        replies = {}
        problems.append(f'transport invocation failed: {type(exc).__name__}')
    if replies.keys() - index.keys():
        problems.append('unexpected reply IDs')
    expected_model = ('fake:' if target['mode'] == 'fake' else '') + target['model']
    counts = {v: dict.fromkeys(('eligible', 'correct', 'other_wrong', 'ungraded',
                               'model_error', 'transport_error', *pair['traps']), 0) for v in VARIANTS}
    results, receipts = {}, []
    for req in requests:
        cid = req.custom_id
        variant, trial = index[cid]
        raw = replies.get(cid)
        reply = raw if isinstance(raw, Reply) and raw.custom_id == cid and isinstance(raw.meta, dict) else None
        outcome, answer, problem = _grade(reply, pair['variants'][variant],
                                          pair['traps'] if variant == 'changed' else {},
                                          expected_model, target['transport'])
        if problem:
            problems.append(f'{cid}: {problem}')
        counts[variant][outcome] += 1
        counts[variant]['eligible'] += int(answer is not None)
        results[variant, trial] = outcome, answer
        receipts.append({'variant': variant, 'trial': trial + 1, 'request': req.log(),
                         'reply': raw.log() if isinstance(raw, Reply) else None,
                         'outcome': outcome, 'answer': answer, 'problem': problem})
    matched = [i for i in range(trials) if all(results[v, i][1] is not None for v in VARIANTS)]
    return {'trials_per_variant': trials, 'target': target, 'simulated': target['mode'] == 'fake',
            'complete': not problems, 'problems': problems, 'counts': counts,
            'matched_eligible': len(matched), 'primary_mechanism': pair['primary'],
            'primary_findings': sum(results['usual', i][0] == 'correct'
                                    and results['changed', i][0] == pair['primary'] for i in matched),
            'receipts': receipts}


def execute(args, cfg, fake=None):
    """Run one command, print a JSON report, and return a process exit code."""
    try:
        if args.cmd not in COMMANDS or args.trials < 1:
            raise ValueError('expected a pair command and positive --trials')
        root = cfg.path('runs') / '_matched_pairs'
        if root.is_symlink():
            raise ValueError('symlink pair root is not allowed')
        dest = _run_path(root, args.run_id)
        source_id = None
        if args.cmd == 'pair-screen':
            design = {'version': VERSION, 'pair': make_pair(args.family, args.seed),
                      'target': _selection(args, cfg, fake)}
        else:
            source_id = args.screen_id
            source = _run_path(root, source_id)
            design, digest = _unseal(source / 'frozen.json')
            screen, _ = _unseal(source / 'screen-receipts.json')
            if (design['version'] != VERSION or screen['design_sha256'] != digest
                    or screen['run_id'] != source_id or not screen['complete']):
                raise ValueError('confirmation requires a complete screen for this frozen design')
            if _selection(args, cfg, fake, design['target']) != design['target']:
                raise ValueError('confirmation model, mode, or request settings differ from screen')
        root.mkdir(parents=True, exist_ok=True)
        dest.mkdir()  # exclusive reservation before any model calls
        digest = _seal(dest / 'frozen.json', design)
        report = _run(cfg, fake, design, args.trials)
        minimum_hits = 1 if source_id is None else (3 * args.trials + 4) // 5
        report['minimum_primary_findings'] = minimum_hits
        if report['simulated']:
            verdict = 'simulated'
        elif report['matched_eligible'] != args.trials or not report['complete']:
            verdict = 'inconclusive'
        elif report['primary_findings'] < minimum_hits:
            verdict = 'no_signal'
        else:
            verdict = 'screen_hit' if source_id is None else 'confirmed_signal'
        report['verdict'] = verdict
        report.update(run_id=args.run_id, screen_id=source_id, design_sha256=digest,
                      command=args.cmd, family=design['pair']['family'])
        filename = 'screen-receipts.json' if source_id is None else 'confirm-receipts.json'
        _seal(dest / filename, report)
        print(json.dumps({**{k: v for k, v in report.items() if k != 'receipts'},
                          'receipt_file': str(dest / filename)}, indent=2))
        return 0 if report['complete'] else 1
    except (OSError, ValueError, TypeError, KeyError) as exc:
        print(json.dumps({'error': str(exc)}))
        return 1
