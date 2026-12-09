// Your product's interface (Session 9). Start here, then replace the task box with screens built around your
// user's real job: tables, evidence views, approve/reject buttons. Ask Claude Code for one screen per prompt.
import { useState } from "react";
import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { Check, Pencil, Play, TriangleAlert, X } from "lucide-react";
import { Button, Card, ErrorBox, PageHeader, Stat } from "./components/ui";

interface Status { model: string; prompt: string; budget_usd: number; spent_usd: number; calls: number; unpriced_calls: number }
interface Finding { title: string; severity: string; evidence: string[] }
interface Result {
  status: string; reason?: string; steps: number; cost_usd: number;
  report?: { summary: string; needs_human: boolean; findings: Finding[] };
}

async function call<T>(path: string, body?: unknown): Promise<T> {
  const res = await fetch(path, body === undefined ? {} : { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) });
  if (!res.ok) throw new Error((await res.json().catch(() => ({}))).detail ?? `${res.status} ${res.statusText}`);
  return res.json();
}

export default function App() {
  const qc = useQueryClient();
  const [task, setTask] = useState("Review borrower Sabarmati Agro Traders (GSTIN 24AAKCS4821M1Z2).");
  const [reviewer, setReviewer] = useState("");
  const [note, setNote] = useState("");
  const status = useQuery({ queryKey: ["status"], queryFn: () => call<Status>("/api/status") });
  const run = useMutation({ mutationFn: () => call<Result>("/api/run", { task }), onSuccess: () => qc.invalidateQueries() });
  const review = useMutation({ mutationFn: (verdict: string) => call("/api/feedback", { task, verdict, note, reviewer }) });
  const r = run.data;
  const s = status.data;

  return (
    <main className="mx-auto max-w-5xl p-4 md:p-8">
      <PageHeader title="Agentic Finance Starter">
        {s ? `Model ${s.model} · prompt ${s.prompt} · synthetic data only` : "Connecting to the API…"}
      </PageHeader>

      {s && (
        <div className="mb-6 grid grid-cols-2 gap-4 md:grid-cols-4">
          <Stat label="Spent" value={`$${s.spent_usd.toFixed(4)}`} hint={`of $${s.budget_usd.toFixed(2)} budget`} />
          <Stat label="Model calls" value={s.calls} />
          <Stat label="Unpriced calls" value={s.unpriced_calls} hint="free or unknown price: flagged, not hidden" />
          <Stat label="Budget used" value={`${Math.min(100, (100 * s.spent_usd) / s.budget_usd).toFixed(1)}%`} />
        </div>
      )}
      {status.isError && <ErrorBox error={status.error} />}

      <Card className="space-y-3">
        <label className="block text-sm font-medium" htmlFor="task">Task for the agent</label>
        <textarea id="task" rows={3} value={task} onChange={(e) => setTask(e.target.value)}
          className="w-full rounded-lg border border-zinc-300 bg-transparent px-3 py-2 text-sm dark:border-zinc-700" />
        <Button onClick={() => run.mutate()} disabled={run.isPending}><Play size={14} /> {run.isPending ? "Working…" : "Run agent"}</Button>
      </Card>
      {run.isError && <div className="mt-4"><ErrorBox error={run.error} /></div>}

      {r && (
        <Card className="mt-6 space-y-4">
          {r.status !== "done" || !r.report ? (
            <p className="text-sm text-red-600">Stopped ({r.status}): {r.reason}</p>
          ) : (
            <>
              {r.report.needs_human && (
                <p className="flex gap-2 rounded-lg bg-amber-50 p-3 text-sm text-amber-800 dark:bg-amber-950/50 dark:text-amber-200">
                  <TriangleAlert size={16} /> Needs human review before any action.
                </p>
              )}
              <div><h2 className="mb-1 font-semibold">Summary</h2><p className="text-sm">{r.report.summary}</p></div>
              <ul className="space-y-2">
                {r.report.findings.map((f) => (
                  <li key={f.title}>
                    <details className="rounded-lg border border-zinc-200 p-3 dark:border-zinc-800">
                      <summary className="cursor-pointer text-sm"><b className="uppercase">[{f.severity}]</b> {f.title}</summary>
                      {f.evidence.map((ev) => <pre key={ev} className="mt-2 whitespace-pre-wrap rounded bg-zinc-100 p-2 text-xs dark:bg-zinc-800">{ev}</pre>)}
                    </details>
                  </li>
                ))}
              </ul>
              <div className="space-y-2 border-t border-zinc-200 pt-4 dark:border-zinc-800">
                <h2 className="font-semibold">Your review</h2>
                <input aria-label="Your name" placeholder="Your name (every review is attributed)" value={reviewer} onChange={(e) => setReviewer(e.target.value)}
                  className="w-full rounded-lg border border-zinc-300 bg-transparent px-3 py-2 text-sm dark:border-zinc-700" />
                <textarea aria-label="Note" rows={2} placeholder="What should the agent do differently? (saved as a lesson)" value={note} onChange={(e) => setNote(e.target.value)}
                  className="w-full rounded-lg border border-zinc-300 bg-transparent px-3 py-2 text-sm dark:border-zinc-700" />
                <div className="flex flex-wrap gap-2">
                  <Button onClick={() => review.mutate("approve")}><Check size={14} /> Approve</Button>
                  <Button variant="danger" onClick={() => review.mutate("reject")}><X size={14} /> Reject</Button>
                  <Button variant="ghost" onClick={() => review.mutate("override")}><Pencil size={14} /> Override</Button>
                </div>
                {review.isSuccess && <p className="text-sm text-emerald-600">Recorded with your name.</p>}
                {review.isError && <ErrorBox error={review.error} />}
              </div>
            </>
          )}
          <p className="text-xs text-zinc-500">Steps: {r.steps} · Cost of this run: ${r.cost_usd.toFixed(6)}</p>
        </Card>
      )}

      <Contradictions reviewer={reviewer} />
    </main>
  );
}

interface Contradiction {
  id: string; explanation: string; strength: "HARD" | "SOFT"; question: string;
  citations: { source_id: string; quote: string; locator: string }[];
}

/** The AI looks for statements that cannot both be true; code has checked every quote; a person decides. */
function Contradictions({ reviewer }: { reviewer: string }) {
  const check = useMutation({ mutationFn: () => call<{ verified: Contradiction[]; rejected_by_code: number }>("/api/contradictions") });
  const decide = useMutation({
    mutationFn: (v: { id: string; verdict: string }) =>
      call("/api/feedback", { task: `contradiction:${v.id}`, verdict: v.verdict, note: "", reviewer }),
  });
  return (
    <Card className="mt-6 space-y-3">
      <h2 className="font-semibold">Contradictions across the evidence</h2>
      <p className="text-sm text-zinc-500">Numbers, documents, recordings, video and images, read together by the AI.</p>
      <Button variant="ghost" onClick={() => check.mutate()} disabled={check.isPending}>
        {check.isPending ? "Checking…" : "Check for contradictions"}
      </Button>
      {check.isError && <ErrorBox error={check.error} />}
      {check.data && (
        <>
          <p className="text-xs text-zinc-500">Code threw out {check.data.rejected_by_code} the AI proposed with quotes it could not find.</p>
          <ul className="space-y-3">
            {check.data.verified.map((c) => (
              <li key={c.id} className="rounded-lg border border-zinc-200 p-3 text-sm dark:border-zinc-800">
                <p><b>{c.strength}</b> · {c.explanation}</p>
                {c.citations.map((x) => (
                  <p key={x.source_id + x.quote} className="mt-1 text-xs text-zinc-500">
                    {x.source_id}{x.locator && ` @ ${x.locator}`}: “{x.quote}”
                  </p>
                ))}
                <div className="mt-2 flex gap-2">
                  <Button disabled={!reviewer.trim()} onClick={() => decide.mutate({ id: c.id, verdict: "approve" })}><Check size={14} /> Confirm</Button>
                  <Button variant="ghost" disabled={!reviewer.trim()} onClick={() => decide.mutate({ id: c.id, verdict: "reject" })}><X size={14} /> Dismiss</Button>
                </div>
              </li>
            ))}
          </ul>
          {!reviewer.trim() && <p className="text-xs text-zinc-500">Enter your name in the review box to confirm or dismiss.</p>}
          {decide.isSuccess && <p className="text-sm text-emerald-600">Recorded with your name.</p>}
        </>
      )}
    </Card>
  );
}
