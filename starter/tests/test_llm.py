"""The AI connection (app/llm.py): routing, keys, answers with tool calls, and pricing. No network is used."""
import pytest

from app import llm
from app.prices import price


def fake_answer(seen):
    def _post(url, headers, body):
        seen.update(url=url, headers=headers, body=body)
        return {"choices": [{"message": {"content": None, "tool_calls": [
                    {"id": "c1", "type": "function", "function": {"name": "get_gst", "arguments": '{"month": "2026-10"}'}}]}}],
                "usage": {"prompt_tokens": 120, "completion_tokens": 30}}
    return _post


@pytest.fixture
def offline_ledger(tmp_path, monkeypatch):
    monkeypatch.setattr(llm, "ledger", llm.CostLedger(tmp_path / "costs.csv"))


@pytest.mark.parametrize("model,address,key_name", [
    ("gemini/some-model", "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions", "GEMINI_API_KEY"),
    ("nvidia/meta/some-model", "https://integrate.api.nvidia.com/v1/chat/completions", "NVIDIA_API_KEY"),
    ("huggingface/org/some-model", "https://router.huggingface.co/v1/chat/completions", "HF_TOKEN"),
])
def test_each_provider_is_called_directly_with_its_own_key(offline_ledger, monkeypatch, model, address, key_name):
    seen = {}
    monkeypatch.setenv(key_name, "test-key")
    monkeypatch.setattr(llm, "_post", fake_answer(seen))
    reply = llm.chat([{"role": "user", "content": "hi"}], model=model)
    assert seen["url"] == address
    assert seen["headers"]["Authorization"] == "Bearer test-key"
    assert seen["body"]["model"] == model.split("/", 1)[1]          # only the first part names the provider
    assert reply["tool_calls"] == [{"id": "c1", "name": "get_gst", "arguments": {"month": "2026-10"}}]
    assert (reply["prompt_tokens"], reply["completion_tokens"]) == (120, 30)


def test_a_missing_key_gives_a_plain_message(offline_ledger, monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    with pytest.raises(llm.LLMError, match="GEMINI_API_KEY is empty"):
        llm.chat([{"role": "user", "content": "hi"}], model="gemini/some-model")


def test_an_unknown_provider_is_refused(offline_ledger):
    with pytest.raises(llm.LLMError, match="not understood"):
        llm.chat([{"role": "user", "content": "hi"}], model="someprovider/x")


def test_prices_are_worked_out_in_code():
    assert price("example-small-model", 1_000_000, 1_000_000) == (0.75, True)
    assert price("a-model-with-no-price", 100, 100) == (0.0, False)
