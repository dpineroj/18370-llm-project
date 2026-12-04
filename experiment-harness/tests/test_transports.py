"""Batch and direct transports against a stand-in for the anthropic SDK (no network)."""

from types import SimpleNamespace

import pytest

from harness import llm
from harness.llm import BatchBackend, DirectBackend, Request


class FakeMsg:
    def __init__(self, text, model="claude-sonnet-5", stop="end_turn", iterations=None):
        self.content = [SimpleNamespace(type="thinking", thinking=""),
                        SimpleNamespace(type="text", text=text)]
        self.model, self.stop_reason = model, stop
        self._usage = {"input_tokens": 1, "output_tokens": 2, "iterations": iterations}

    def to_dict(self):
        return {"usage": self._usage, "stop_details": None}


class APIStatusError(Exception):
    def __init__(self, status_code, message):
        super().__init__(message)
        self.status_code, self.message = status_code, message


class APIConnectionError(Exception):
    pass


SDK = SimpleNamespace(APIStatusError=APIStatusError, APIConnectionError=APIConnectionError)


class FakeBatches:
    def __init__(self, results, polls=2):
        self.results_list, self.polls, self.created = results, polls, None

    def create(self, requests):
        self.created = requests
        return SimpleNamespace(id="msgbatch_1", processing_status="in_progress")

    def retrieve(self, bid):
        self.polls -= 1
        return SimpleNamespace(id=bid, processing_status="ended" if self.polls <= 0
                               else "in_progress")

    def results(self, bid):
        return iter(self.results_list)

    def cancel(self, bid):
        pass


def req(cid, **kw):
    return Request(custom_id=cid, role="standin", model="claude-sonnet-5", user="Q?", **kw)


def test_custom_id_is_validated():
    with pytest.raises(ValueError):
        req("bad id with spaces")


def test_batch_maps_results_by_custom_id_and_marks_missing(monkeypatch):
    results = [
        SimpleNamespace(custom_id="b", result=SimpleNamespace(type="succeeded",
                                                              message=FakeMsg("B"))),
        SimpleNamespace(custom_id="a", result=SimpleNamespace(type="errored",
                                                              error="overloaded")),
    ]
    batches = FakeBatches(results)
    client = SimpleNamespace(messages=SimpleNamespace(batches=batches))
    monkeypatch.setattr(llm, "_client", lambda: (SDK, client))
    out = BatchBackend(poll_seconds=0, sleep=lambda s: None).run(
        [req("a"), req("b"), req("c", effort="low", system="sys")])
    assert out["b"].ok and out["b"].text == "B" and out["b"].meta["batch_id"] == "msgbatch_1"
    assert not out["a"].ok and "overloaded" in out["a"].error
    assert not out["c"].ok and "no result" in out["c"].error
    params_c = batches.created[2]["params"]
    assert params_c["output_config"] == {"effort": "low"} and params_c["system"] == "sys"
    assert "fallbacks" not in params_c  # never on the stand-in / batch


def test_direct_uses_fallbacks_only_for_supported_models(monkeypatch):
    seen = []

    def plain_create(**params):
        seen.append(("plain", params))
        return FakeMsg("x")

    def beta_create(**params):
        seen.append(("beta", params))
        return FakeMsg("y", model="claude-opus-5-5",
                       iterations=[{"type": "message"}, {"type": "fallback_message"}])

    client = SimpleNamespace(messages=SimpleNamespace(create=plain_create),
                             beta=SimpleNamespace(messages=SimpleNamespace(create=beta_create)))
    monkeypatch.setattr(llm, "_client", lambda: (SDK, client))
    schema = {"type": "object"}
    out = DirectBackend(concurrency=1, fallbacks="default").run([
        Request("g1", "grader", "claude-opus-5-5", "u", schema=schema),
        Request("s1", "standin", "claude-sonnet-5", "u"),
    ])
    kinds = dict((p["model"], k) for k, p in seen)
    assert kinds == {"claude-opus-5-5": "beta", "claude-sonnet-5": "plain"}
    beta_params = next(p for k, p in seen if k == "beta")
    assert beta_params["fallbacks"] == "default"
    assert beta_params["output_config"]["format"]["schema"] == schema
    assert out["g1"].meta["fallback_ran"] is True and out["s1"].meta["fallback_ran"] is False


def test_direct_reports_refusal_and_http_errors(monkeypatch):
    def create(**params):
        if params["messages"][0]["content"] == "refuse":
            return FakeMsg("", stop="refusal")
        raise APIStatusError(429, "rate limited")

    client = SimpleNamespace(messages=SimpleNamespace(create=create))
    monkeypatch.setattr(llm, "_client", lambda: (SDK, client))
    out = DirectBackend(concurrency=1, fallbacks=None).run([
        Request("a", "standin", "claude-sonnet-5", "refuse"),
        Request("b", "standin", "claude-sonnet-5", "other"),
    ])
    assert not out["a"].ok and out["a"].error.startswith("refusal")
    assert not out["b"].ok and "429" in out["b"].error
