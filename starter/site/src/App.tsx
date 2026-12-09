import { lazy, Suspense, useEffect, useState } from "react";
import { motion, useReducedMotion } from "motion/react";
import Lenis from "lenis";
import { site } from "./content";

const Hero3D = lazy(() => import("./Hero3D"));       // the 3D scene loads after the words are on screen

function canRender3D() {
  try {
    const c = document.createElement("canvas");
    return !!(c.getContext("webgl2") || c.getContext("webgl"));
  } catch {
    return false;
  }
}

const reveal = { initial: { opacity: 0, y: 24 }, whileInView: { opacity: 1, y: 0 }, viewport: { once: true, margin: "-80px" },
                 transition: { duration: 0.6, ease: [0.2, 0.7, 0.2, 1] as const } };

export default function App() {
  const reduce = useReducedMotion();
  const [threeD, setThreeD] = useState(false);
  useEffect(() => {
    setThreeD(!reduce && canRender3D());
    if (reduce) return;
    const lenis = new Lenis();                       // smooth scrolling; off when the visitor prefers less motion
    let id = requestAnimationFrame(function raf(t) { lenis.raf(t); id = requestAnimationFrame(raf); });
    return () => { cancelAnimationFrame(id); lenis.destroy(); };
  }, [reduce]);

  return (
    <div className="min-h-screen bg-ink text-paper">
      <header className="fixed inset-x-0 top-0 z-20 border-b border-white/5 bg-ink/60 backdrop-blur">
        <nav className="mx-auto flex max-w-6xl items-center justify-between px-4 py-3">
          <a href="#top" className="flex items-center gap-2 font-display text-lg font-semibold">
            <img src={`${import.meta.env.BASE_URL}logo.svg`} alt="" className="h-7 w-7" /> {site.name}
          </a>
          <a href={site.cta.href} className="rounded-full bg-signal px-4 py-1.5 text-sm font-semibold text-ink hover:brightness-110">{site.cta.label}</a>
        </nav>
      </header>

      <main id="top">
        <section className="relative flex min-h-[100svh] items-center overflow-hidden pt-16">
          <div className="pointer-events-none absolute inset-0 bg-[radial-gradient(60%_50%_at_70%_40%,rgba(232,163,61,0.18),transparent_70%)]" />
          <div className="absolute inset-0 opacity-40 md:left-1/3 md:opacity-100" aria-hidden="true">
            {threeD && <Suspense fallback={null}><Hero3D /></Suspense>}
          </div>
          <div className="relative mx-auto w-full max-w-6xl px-4">
            <motion.div {...reveal} className="max-w-xl">
              <p className="mb-4 text-sm font-medium uppercase tracking-[0.2em] text-signal">Agentic credit investigation</p>
              <h1 className="font-display text-5xl font-semibold leading-[1.05] tracking-tight md:text-7xl">{site.tagline}</h1>
              <p className="mt-6 text-lg text-mist">{site.intro}</p>
              <div className="mt-8 flex flex-wrap gap-3">
                <a href={site.cta.href} className="rounded-full bg-signal px-6 py-3 font-semibold text-ink hover:brightness-110">{site.cta.label}</a>
                <a href={site.secondaryCta.href} className="rounded-full border border-white/20 px-6 py-3 font-semibold hover:bg-white/5">{site.secondaryCta.label}</a>
              </div>
            </motion.div>
          </div>
        </section>

        <section className="mx-auto max-w-6xl px-4 py-24">
          <motion.div {...reveal} className="max-w-3xl">
            <h2 className="font-display text-3xl font-semibold md:text-5xl">{site.problem.title}</h2>
            <p className="mt-5 text-lg text-mist">{site.problem.body}</p>
          </motion.div>
        </section>

        <section id="how" className="mx-auto max-w-6xl px-4 py-24">
          <h2 className="mb-10 font-display text-3xl font-semibold md:text-5xl">How it works</h2>
          <ol className="grid gap-4 md:grid-cols-3">
            {site.steps.map((s, i) => (
              <motion.li key={s.title} {...reveal} transition={{ ...reveal.transition, delay: i * 0.1 }}
                className="rounded-[var(--brand-radius)] border border-white/10 bg-white/[0.03] p-6">
                <span className="font-display text-sm text-signal">0{i + 1}</span>
                <h3 className="mt-2 font-display text-xl font-semibold">{s.title}</h3>
                <p className="mt-2 text-mist">{s.body}</p>
              </motion.li>
            ))}
          </ol>
        </section>

        <section className="mx-auto max-w-6xl px-4 py-24">
          <div className="grid gap-4 md:grid-cols-2">
            {site.features.map((f) => (
              <motion.article key={f.title} {...reveal}
                className="rounded-[var(--brand-radius)] border border-white/10 bg-gradient-to-b from-white/[0.06] to-transparent p-7">
                <h3 className="font-display text-xl font-semibold">{f.title}</h3>
                <p className="mt-2 text-mist">{f.body}</p>
              </motion.article>
            ))}
          </div>
        </section>

        <section className="mx-auto max-w-6xl px-4 py-24">
          <motion.div {...reveal} className="rounded-[var(--brand-radius)] border border-signal/30 bg-signal/[0.06] p-8 md:p-12">
            <h2 className="font-display text-3xl font-semibold md:text-4xl">{site.proof.title}</h2>
            <p className="mt-4 max-w-3xl text-lg">{site.proof.body}</p>
            <p className="mt-3 text-sm text-mist">{site.proof.note}</p>
          </motion.div>
        </section>

        <section className="mx-auto max-w-6xl px-4 pb-28 pt-8 text-center">
          <h2 className="font-display text-3xl font-semibold md:text-5xl">See it on your own cases</h2>
          <a href={site.cta.href} className="mt-8 inline-block rounded-full bg-signal px-8 py-4 text-lg font-semibold text-ink hover:brightness-110">{site.cta.label}</a>
        </section>
      </main>

      <footer className="border-t border-white/10 px-4 py-8 text-center text-sm text-mist">{site.footer}</footer>
    </div>
  );
}
