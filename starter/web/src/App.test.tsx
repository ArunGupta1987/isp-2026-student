// Front-end tests (npm test). The API is faked here; tests/test_api.py tests the real one.
import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import App from "./App";

const RESULT = {
  status: "done", steps: 3, cost_usd: 0.0001,
  report: { summary: "Turnover fell; payer concentration is high.", needs_human: true,
    findings: [{ title: "One payer is 62% of credits", severity: "high", evidence: ["bank_credits: ..."] }] },
};

beforeEach(() => {
  vi.stubGlobal("fetch", vi.fn(async (url: string) => {
    const data = url === "/api/status"
      ? { model: "mock", prompt: "agent_v1.md", budget_usd: 5, spent_usd: 0, calls: 0, unpriced_calls: 0 }
      : url === "/api/run" ? RESULT : { recorded: true };
    return new Response(JSON.stringify(data), { status: 200 });
  }));
});

test("runs the agent and shows its findings and the human-review warning", async () => {
  render(<QueryClientProvider client={new QueryClient()}><App /></QueryClientProvider>);
  await userEvent.click(screen.getByRole("button", { name: /Run agent/ }));
  expect(await screen.findByText("Turnover fell; payer concentration is high.")).toBeInTheDocument();
  expect(screen.getByText(/Needs human review/)).toBeInTheDocument();
  expect(screen.getByText(/One payer is 62% of credits/)).toBeInTheDocument();
});

test("contradictions show the code check and both quotes", async () => {
  vi.stubGlobal("fetch", vi.fn(async (url: string) => new Response(JSON.stringify(
    url === "/api/contradictions"
      ? { verified: [{ id: "c1", explanation: "Declared sales are below money received.", strength: "HARD", question: "",
          citations: [{ source_id: "gst_turnover", quote: "INR 30.4 lakh", locator: "" }, { source_id: "bank_credits", quote: "INR 44.1 lakh", locator: "" }] }],
          rejected_by_code: 1 }
      : { model: "mock", prompt: "agent_v1.md", budget_usd: 5, spent_usd: 0, calls: 0, unpriced_calls: 0 }), { status: 200 })));
  render(<QueryClientProvider client={new QueryClient()}><App /></QueryClientProvider>);
  await userEvent.click(screen.getByRole("button", { name: /Check for contradictions/ }));
  expect(await screen.findByText(/Declared sales are below money received/)).toBeInTheDocument();
  expect(screen.getByText(/Code threw out 1/)).toBeInTheDocument();
});
