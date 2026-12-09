// Small building blocks in the shadcn/ui style: plain React + Tailwind, copied into the project, yours to change.
import type { ComponentProps, ReactNode } from "react";
import { cn } from "../lib/utils";

export function Card({ className, ...p }: ComponentProps<"div">) {
  return (
    <div
      className={cn("rounded-xl border border-zinc-200 bg-white p-5 shadow-sm dark:border-zinc-800 dark:bg-zinc-900", className)}
      {...p}
    />
  );
}

type Variant = "primary" | "ghost" | "danger";
const BUTTON: Record<Variant, string> = {
  primary: "bg-zinc-900 text-white hover:bg-zinc-700 dark:bg-white dark:text-zinc-900 dark:hover:bg-zinc-200",
  ghost: "border border-zinc-300 hover:bg-zinc-100 dark:border-zinc-700 dark:hover:bg-zinc-800",
  danger: "border border-red-300 text-red-700 hover:bg-red-50 dark:border-red-900 dark:text-red-300 dark:hover:bg-red-950",
};

export function Button({ className, variant = "primary", ...p }: ComponentProps<"button"> & { variant?: Variant }) {
  return (
    <button
      className={cn("inline-flex items-center gap-2 rounded-lg px-3.5 py-2 text-sm font-medium transition disabled:opacity-50", BUTTON[variant], className)}
      {...p}
    />
  );
}

export function Stat({ label: l, value, hint }: { label: string; value: ReactNode; hint?: string }) {
  return (
    <Card className="p-4">
      <div className="text-xs font-medium uppercase tracking-wider text-zinc-500">{l}</div>
      <div className="mt-1 text-2xl font-semibold tabular-nums">{value}</div>
      {hint && <div className="mt-1 text-xs text-zinc-500">{hint}</div>}
    </Card>
  );
}

export function PageHeader({ title, children }: { title: string; children?: ReactNode }) {
  return (
    <header className="mb-6">
      <h1 className="text-2xl font-semibold tracking-tight">{title}</h1>
      {children && <p className="mt-1 max-w-3xl text-sm text-zinc-500">{children}</p>}
    </header>
  );
}

export function Loading() {
  return (
    <div className="animate-pulse space-y-3" role="status" aria-label="Loading">
      {[0, 1, 2].map((i) => (
        <div key={i} className="h-20 rounded-xl bg-zinc-200 dark:bg-zinc-800" />
      ))}
    </div>
  );
}

export function ErrorBox({ error }: { error: unknown }) {
  return (
    <Card role="alert" className="border-red-300 text-sm text-red-700 dark:border-red-900 dark:text-red-300">
      {error instanceof Error ? error.message : String(error)}
    </Card>
  );
}
