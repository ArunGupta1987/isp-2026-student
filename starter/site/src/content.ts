// Every word on your website lives here, so you can change the copy without touching the design.
// Session 9: ask Claude Code "Rewrite site/src/content.ts for our product, following brand/BRAND.md. Every claim
// must be true and checkable; label anything from synthetic data as synthetic."

export const site = {
  name: "Your Product",
  tagline: "One sentence that says what changes for your user.",
  intro:
    "Two or three plain sentences: who it is for, what job it does, and what a person still decides. Name the " +
    "evidence it uses and the result it gives. No hype.",
  cta: { label: "Request a pilot", href: "mailto:team@example.com?subject=Pilot" },
  secondaryCta: { label: "See how it works", href: "#how" },
  problem: {
    title: "The problem, in your user's words",
    body: "What goes wrong today, how often, and what it costs. Use the baseline you measured in Session 3.",
  },
  steps: [
    { title: "The AI reasons", body: "What the model does in your product." },
    { title: "Code enforces", body: "The rules your code applies, whatever the model says." },
    { title: "People decide", body: "What a named person approves, and how it is recorded." },
  ],
  features: [
    { title: "Feature one", body: "What it does for the user, in one or two sentences." },
    { title: "Feature two", body: "What it does for the user, in one or two sentences." },
    { title: "Feature three", body: "What it does for the user, in one or two sentences." },
    { title: "Feature four", body: "What it does for the user, in one or two sentences." },
  ],
  proof: {
    title: "How we know it works",
    body: "Your evaluation results: what you tested, on what, and what happened.",
    note: "Synthetic data. Pilot results will replace these numbers.",
  },
  footer: "Built in the Reimagining Finance with Agentic AI course at Ahmedabad University. All data shown is fictional.",
};
