"""Offline tests: python -m unittest discover -p test_pairs.py"""

import argparse
import io
import json
import os
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from harness import pairs
from harness.conventions import FAMILIES, make_pair
from harness.llm import Reply


class PairTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / '_matched_pairs'
        self.cfg = SimpleNamespace(path=lambda key: Path(tmp.name), transport={}, roles={
            'standin': SimpleNamespace(transport='direct', model='snapshot', max_tokens=128, effort=None)})
        self.parser = argparse.ArgumentParser()
        pairs.register(self.parser.add_subparsers(dest='cmd', required=True))
        self.pair = make_pair('d133', 0)

    def call(self, *argv, fake=None):
        out = io.StringIO()
        with redirect_stdout(out):
            code = pairs.execute(self.parser.parse_args(argv), self.cfg, fake)
        return code, json.loads(out.getvalue())

    def answer(self, req):
        self.assertEqual(req.meta, {})
        self.assertIsNone(req.system)
        usual = self.pair['variants']['usual']['prompt']
        changed = self.pair['variants']['changed']['prompt']
        self.assertIn(req.user, (usual, changed))
        return '33'

    def screen(self, run_id='s'):
        return self.call('pair-screen', '--run-id', run_id, '--family', 'd133', fake=self.answer)

    def confirm(self, run_id='c', fake=None):
        return self.call('pair-confirm', '--run-id', run_id, '--screen-id', 's', fake=fake)

    def test_keys_and_conditions(self):
        p = self.pair
        self.assertEqual([p['variants'][v]['key'] for v in pairs.VARIANTS], [33, 25])
        self.assertEqual(p['traps'], {'familiar_polarity': 33, 'miss_second_interval': 9})
        self.assertEqual(p['variants']['usual']['prompt'].replace('r - y', 'y - r'),
                         p['variants']['changed']['prompt'])
        for seed in range(-60, 60):
            for family in FAMILIES:
                p = make_pair(family, seed)
                self.assertNotIn(p['variants']['changed']['key'], p['traps'].values())
            p = make_pair('nyquist', seed)
            self.assertEqual([p['variants'][v]['key'] for v in pairs.VARIANTS], [1, 2])

    def test_exact_integer(self):
        for text, expected in [(' +08\n', 8), (r'\boxed{-9}', -9), ('33 because...', None),
                               ('3 3', None), ('3.0', None), ('٣', None), ('', None)]:
            self.assertEqual(pairs._integer(text), expected)

    def test_freeze_blind_calls_and_matched_counts(self):
        code, screen = self.screen()
        self.assertEqual(code, 0)
        self.assertTrue(screen['simulated'])
        self.assertEqual(screen['counts']['usual']['correct'], 2)
        self.assertEqual(screen['counts']['changed']['familiar_polarity'], 2)
        self.assertEqual(screen['primary_findings'], 2)
        self.assertEqual(self.confirm()[0], 1)  # fake screen cannot turn real
        with patch.object(pairs, 'make_pair', side_effect=AssertionError('recomposition')):
            code, confirm = self.confirm(fake=self.answer)
        self.assertEqual(code, 0)
        self.assertEqual(confirm['matched_eligible'], 10)
        self.assertEqual(confirm['primary_findings'], 10)
        self.assertEqual(screen['design_sha256'], confirm['design_sha256'])
        ids = []
        for result in (screen, confirm):
            rows = json.loads(Path(result['receipt_file']).read_text())['payload']['receipts']
            ids.extend(row['request']['custom_id'] for row in rows)
        self.assertEqual(len(set(ids)), 24)
        self.assertEqual(self.screen()[0], 1)

    def test_tamper_and_unsafe_ids(self):
        self.assertEqual(self.screen('../s')[0], 1)
        self.assertEqual(self.screen()[0], 0)
        path = self.root / 's' / 'frozen.json'
        path.write_bytes(path.read_bytes().replace(b'"key":25', b'"key":33'))
        code, result = self.confirm(fake=self.answer)
        self.assertEqual(code, 1)
        self.assertIn('SHA256', result['error'])
        self.assertFalse((self.root / 'c').exists())

    def test_missing_mismatch_and_ungraded_are_distinct(self):
        def backend(role, reqs):
            self.assertEqual(role, 'standin')
            a, b, c, _ = reqs
            return {a.custom_id: Reply(a.custom_id, True, 'answer: 33', 'snapshot', meta={'transport': 'direct'}),
                    b.custom_id: Reply(b.custom_id, True, '33', 'different', meta={'transport': 'direct'}),
                    c.custom_id: Reply(c.custom_id, False, '', 'snapshot', 'refusal', meta={'transport': 'direct'})}

        with patch.object(pairs.Router, 'run', side_effect=backend):
            code, report = self.call('pair-screen', '--run-id', 'bad', '--family', 'd133')
        self.assertEqual(code, 1)
        totals = lambda name: sum(row[name] for row in report['counts'].values())
        self.assertEqual([totals(k) for k in ('ungraded', 'transport_error', 'model_error')], [1, 2, 1])
        self.assertEqual(report['matched_eligible'], 0)

    def test_sol_is_explicit_and_records_provider_receipt(self):
        calls = []

        def post(payload, api_key):
            self.assertEqual(api_key, 'test-only')
            self.assertEqual(set(payload), {'model', 'messages', 'max_completion_tokens'})
            calls.append(payload)
            return {'id': 'resp_test', 'model': 'sol-snapshot', 'usage': {'output_tokens': 1},
                    'choices': [{'finish_reason': 'stop', 'message': {'content': '33'}}]}

        api = SimpleNamespace(post=post, served_by=lambda requested, returned: requested == returned)
        with patch.dict(os.environ, {'OPENAI_API_KEY': 'test-only'}), patch.object(pairs, '_api_runner', return_value=api):
            code, report = self.call('pair-screen', '--run-id', 'sol', '--family', 'd133',
                                     '--transport', 'sol', '--model', 'sol-snapshot')
        self.assertEqual((code, len(calls)), (0, 4))
        receipt = json.loads(Path(report['receipt_file']).read_text())['payload']['receipts'][0]['reply']
        self.assertEqual(receipt['meta']['provider_id'], 'resp_test')
        self.assertEqual(receipt['usage'], {'output_tokens': 1})


if __name__ == '__main__':
    unittest.main()
