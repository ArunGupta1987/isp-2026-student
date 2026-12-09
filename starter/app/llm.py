"""One door to every LLM: model switching, cost recording and the budget cap all happen here.

    from app.llm import chat
    reply = chat(messages, tools=TOOL_SPECS, purpose="review")
    reply["content"], reply["tool_calls"], reply["cost_usd"]

Your agent code never calls a provider directly, so switching models is a one-line change in .env (MODEL=...).
There is no go-between library or service: each request goes straight from this file to the company you chose,
using the plain web request library httpx. The three course back-ups all accept the same request format (the
"OpenAI-compatible chat completions" format), so one small function serves them all:

    MODEL=mock                      offline scripted answers, no key, no cost (the default)
    MODEL=gemini/<model-id>         Google AI Studio            key: GEMINI_API_KEY
    MODEL=nvidia/<model-id>         build.nvidia.com            key: NVIDIA_API_KEY
    MODEL=huggingface/<model-id>    Hugging Face Inference      key: HF_TOKEN

Model ids may contain "/" themselves (for example nvidia/meta/llama-3.3-70b-instruct): only the first part names
the provider. Check each site for its current model ids.
"""
from __future__ import annotations

import json
import os
import time
import uuid

import httpx

from app import config
from app.costs import CostLedger
from app.prices import price

ledger = CostLedger(config.COST_LEDGER)

# provider name -> (base address of its chat API, environment variable holding the key, where to get a key)
PROVIDERS = {
    "gemini": ("https://generativelanguage.googleapis.com/v1beta/openai", "GEMINI_API_KEY",
               "aistudio.google.com, Get API key"),
    "nvidia": ("https://integrate.api.nvidia.com/v1", "NVIDIA_API_KEY", "build.nvidia.com, your profile, API keys"),
    "huggingface": ("https://router.huggingface.co/v1", "HF_TOKEN",
                    "huggingface.co, Settings, Access Tokens (with inference permission)"),
}
ALIASES = {"nvidia_nim": "nvidia", "hf": "huggingface"}
TIMEOUT_SECONDS = float(os.getenv("LLM_TIMEOUT_SECONDS", "60"))


class LLMError(RuntimeError):
    """The model could not be reached or gave an unusable answer. The message says why, in plain words."""


def _price(model: str, prompt_tokens: int, completion_tokens: int) -> tuple[float, bool]:
    return price(model, prompt_tokens, completion_tokens)


def _route(model: str) -> tuple[str, str, str]:
    """Split 'provider/model-id' and return (chat address, model id, api key)."""
    provider, _, model_id = model.partition("/")
    provider = ALIASES.get(provider, provider)
    if provider not in PROVIDERS or not model_id:
        raise LLMError(f"MODEL={model!r} is not understood. Use mock, or one of: "
                       + ", ".join(f"{p}/<model-id>" for p in PROVIDERS))
    base, key_name, where = PROVIDERS[provider]
    key = os.getenv(key_name, "").strip()
    if not key:
        raise LLMError(f"{key_name} is empty. Create a key at {where}, then put it in your .env file "
                       f"as {key_name}=... (never in code, never in a chat).")
    return f"{base}/chat/completions", model_id, key


def _post(url: str, headers: dict, body: dict) -> dict:
    """Send one request and return the JSON answer. Kept separate so tests can replace it."""
    try:
        resp = httpx.post(url, headers=headers, json=body, timeout=TIMEOUT_SECONDS)
    except httpx.HTTPError as e:
        raise LLMError(f"Could not reach the model ({type(e).__name__}). Check your internet connection.") from e
    if resp.status_code != 200:
        raise LLMError(f"The model service answered {resp.status_code}: {resp.text[:300]}")
    return resp.json()


def _call_provider(model: str, messages: list[dict], tools: list[dict] | None) -> dict:
    url, model_id, key = _route(model)
    body = {"model": model_id, "messages": messages}
    if tools:
        body["tools"] = tools
    data = _post(url, {"Authorization": f"Bearer {key}"}, body)
    try:
        msg = data["choices"][0]["message"]
    except (KeyError, IndexError, TypeError) as e:
        raise LLMError(f"The model's answer had no message: {str(data)[:300]}") from e
    calls = []
    for tc in msg.get("tool_calls") or []:
        try:
            args = json.loads(tc["function"].get("arguments") or "{}")
        except json.JSONDecodeError:
            args = {"_unparsed": tc["function"].get("arguments")}
        calls.append({"id": tc.get("id") or f"call_{uuid.uuid4().hex[:8]}", "name": tc["function"]["name"],
                      "arguments": args})
    usage = data.get("usage") or {}
    return {"content": msg.get("content"), "tool_calls": calls,
            "prompt_tokens": usage.get("prompt_tokens") or _estimate_tokens(messages),
            "completion_tokens": usage.get("completion_tokens") or _estimate_tokens(msg)}


def chat(messages: list[dict], tools: list[dict] | None = None, purpose: str = "general",
         model: str | None = None) -> dict:
    """Send messages to the model; return a normalised reply. Blocks if the budget is spent."""
    model = model or config.MODEL
    ledger.check_budget(config.BUDGET_USD)          # code enforces the budget, before spending
    started = time.time_ns()

    if model == "mock":
        reply = _mock_reply(messages, tools, purpose)
        cost, priced = _price(config.MOCK_PRICED_AS, reply["prompt_tokens"], reply["completion_tokens"])
    else:
        reply = _call_provider(model, messages, tools)
        cost, priced = _price(model, reply["prompt_tokens"], reply["completion_tokens"])

    ledger.record(model, purpose, reply["prompt_tokens"], reply["completion_tokens"], cost, priced)
    reply["cost_usd"], reply["priced"], reply["model"] = cost, priced, model
    if config.LANGFUSE_ENABLED:
        _trace(model, purpose, messages, reply, started)
    return reply


# ---------------------------------------------------------------------------------------
# Optional tracing to Langfuse (Sessions 7 and 11), with no extra library: one OpenTelemetry span per call, sent as JSON to
# Langfuse's OpenTelemetry address. Tracing must never break the agent, so any failure here is ignored.
# ---------------------------------------------------------------------------------------
def _trace(model: str, purpose: str, messages: list[dict], reply: dict, started_ns: int) -> None:
    def attr(k, v):
        return {"key": k, "value": {"intValue": str(v)} if isinstance(v, int) else {"stringValue": str(v)}}
    span = {"traceId": uuid.uuid4().hex, "spanId": uuid.uuid4().hex[:16], "name": f"llm:{purpose}", "kind": 3,
            "startTimeUnixNano": str(started_ns), "endTimeUnixNano": str(time.time_ns()),
            "attributes": [attr("langfuse.observation.type", "generation"), attr("gen_ai.request.model", model),
                           attr("gen_ai.usage.input_tokens", int(reply["prompt_tokens"])),
                           attr("gen_ai.usage.output_tokens", int(reply["completion_tokens"])),
                           attr("langfuse.observation.input", json.dumps(messages, default=str)[:20000]),
                           attr("langfuse.observation.output", json.dumps(reply.get("content"), default=str)[:20000]),
                           attr("purpose", purpose), attr("cost_usd", f"{reply['cost_usd']:.6f}")]}
    body = {"resourceSpans": [{"resource": {"attributes": [attr("service.name", "agentic-finance-starter")]},
                               "scopeSpans": [{"scope": {"name": "app.llm"}, "spans": [span]}]}]}
    try:
        httpx.post(f"{config.LANGFUSE_HOST}/api/public/otel/v1/traces", json=body, timeout=5,
                   auth=(os.getenv("LANGFUSE_PUBLIC_KEY", ""), os.getenv("LANGFUSE_SECRET_KEY", "")))
    except Exception:
        pass


# ---------------------------------------------------------------------------------------
# Offline mock: a scripted stand-in for an LLM so the app, tests and demos run with no key.
# First call: ask for every available tool. Next call: summarise the tool results as JSON.
# ---------------------------------------------------------------------------------------
def _estimate_tokens(obj) -> int:
    return max(1, len(json.dumps(obj, default=str)) // 4)


def _mock_contradictions(prompt: str) -> str:
    """A typical model's answer: one real contradiction quoted from the first two sources, and one invented quote
    (which the code check in app/contradictions.py throws out)."""
    blocks = [b.split("\n", 2) for b in prompt.split("\n\n") if b.startswith("[")]
    srcs = [(b[0][1:b[0].index("]")], b[1]) for b in blocks if len(b) > 1]
    if len(srcs) < 2:
        return json.dumps({"contradictions": []})
    quote = lambda line: " ".join(line.split("] ", 1)[-1].split()[:5])
    (a, la), (b, lb) = srcs[0], srcs[1]
    return json.dumps({"contradictions": [
        {"id": "c1", "explanation": "Mock: these two statements need checking against each other.", "confidence": 0.6,
         "question": "Ask for the documents behind both.",
         "citations": [{"source_id": a, "quote": quote(la)}, {"source_id": b, "quote": quote(lb)}]},
        {"id": "c2", "explanation": "Mock: an invented quote, to show the code check.", "confidence": 0.9,
         "citations": [{"source_id": a, "quote": "the borrower admitted everything"}, {"source_id": b, "quote": quote(lb)}]}]})


def _mock_reply(messages, tools, purpose="general"):
    if purpose in ("contradictions", "vision"):
        content = (_mock_contradictions(messages[-1]["content"]) if purpose == "contradictions"
                   else "Mock description: an image of a warehouse yard.")
        return {"content": content, "tool_calls": [], "prompt_tokens": _estimate_tokens(messages),
                "completion_tokens": _estimate_tokens(content)}
    used_tools = any(m.get("role") == "tool" for m in messages)
    if tools and not used_tools:
        from app.tools import MOCK_ARGS  # example arguments the mock "chooses" for each tool
        calls = [{"id": f"call_{i}", "name": t["function"]["name"],
                  "arguments": MOCK_ARGS.get(t["function"]["name"], {})}
                 for i, t in enumerate(tools)]
        content = None
        out = calls
    else:
        results = [json.loads(m["content"]) for m in messages if m.get("role") == "tool"]
        content = json.dumps({"summary": "Mock review: tool results collected; a human should review the findings.",
                              "findings": [{"title": "Mock finding", "evidence": [json.dumps(r)[:120] for r in results],
                                            "severity": "medium"}],
                              "needs_human": True})
        calls, out = [], content
    return {"content": content, "tool_calls": calls,
            "prompt_tokens": _estimate_tokens(messages), "completion_tokens": _estimate_tokens(out)}
