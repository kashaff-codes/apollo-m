"use client";

import { useEffect, useRef, useState, useSyncExternalStore } from "react";

const QUERY = "(prefers-reduced-motion: reduce)";
const subscribe = (cb: () => void) => {
  const m = window.matchMedia(QUERY);
  m.addEventListener("change", cb);
  return () => m.removeEventListener("change", cb);
};

type Side = {
  eyebrow: string;
  name: string;
  line: string;
  points: string[];
  href: string;
  cta: string;
};

/**
 * 3D product flip: one card, two products. Scrolling through the section turns
 * the card from APOLLO-M (whole communities) to CEREBRO (single items); the
 * label changes mid-turn because each face hides its back.
 * With reduced motion the two faces simply sit side by side.
 */
export default function ProductFlip({
  front,
  back,
}: {
  front: Side;
  back: Side;
}) {
  const wrap = useRef<HTMLDivElement>(null);
  const [deg, setDeg] = useState(0);
  const reduce = useSyncExternalStore(
    subscribe,
    () => window.matchMedia(QUERY).matches,
    () => false,
  );

  useEffect(() => {
    if (reduce) return;
    let raf = 0;
    const onScroll = () => {
      cancelAnimationFrame(raf);
      raf = requestAnimationFrame(() => {
        const el = wrap.current;
        if (!el) return;
        const r = el.getBoundingClientRect();
        const travel = r.height - window.innerHeight;
        const p = Math.min(1, Math.max(0, -r.top / Math.max(1, travel)));
        // hold each face a little before and after the turn
        const e = Math.min(1, Math.max(0, (p - 0.2) / 0.6));
        setDeg(e * 180);
      });
    };
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", onScroll);
    return () => {
      cancelAnimationFrame(raf);
      window.removeEventListener("scroll", onScroll);
      window.removeEventListener("resize", onScroll);
    };
  }, [reduce]);

  const face = (s: Side, dark: boolean) => (
    <div
      className={`flex h-full flex-col justify-between rounded-3xl p-8 ring-1 sm:p-10 ${
        dark
          ? "bg-night text-white ring-white/10"
          : "bg-card text-ink ring-ink/10"
      }`}
    >
      <div>
        <p
          className={`font-mono text-xs uppercase tracking-wider ${dark ? "text-amber" : "text-violet"}`}
        >
          {s.eyebrow}
        </p>
        <p className="mt-2 font-serif text-5xl tracking-tight">{s.name}</p>
        <p className={`mt-3 text-lg ${dark ? "text-white/80" : "text-ink/75"}`}>
          {s.line}
        </p>
        <ul className="mt-6 space-y-2">
          {s.points.map((pt) => (
            <li
              key={pt}
              className={`flex gap-3 ${dark ? "text-white/85" : "text-ink/80"}`}
            >
              <span className={dark ? "text-amber" : "text-violet"}>
                &#9642;
              </span>
              {pt}
            </li>
          ))}
        </ul>
      </div>
      <a
        href={s.href}
        className={`mt-8 inline-flex w-fit items-center gap-2 rounded-full px-5 py-2 text-sm font-medium transition hover:-translate-y-0.5 ${
          dark ? "bg-amber text-night" : "bg-violet text-white"
        }`}
      >
        {s.cta} &rarr;
      </a>
    </div>
  );

  if (reduce)
    return (
      <div className="grid gap-4 md:grid-cols-2">
        <div className="min-h-[420px]">{face(front, false)}</div>
        <div className="min-h-[420px]">{face(back, true)}</div>
      </div>
    );

  return (
    <div ref={wrap} className="relative h-[220vh]">
      <div className="sticky top-16 flex h-[calc(100vh-5rem)] items-center justify-center [perspective:1600px]">
        <div
          className="relative h-[min(560px,80vh)] w-full max-w-3xl transition-transform duration-100 [transform-style:preserve-3d]"
          style={{
            transform: `rotateY(${deg}deg) rotateX(${Math.sin((deg / 180) * Math.PI) * 6}deg)`,
          }}
        >
          <div className="absolute inset-0 [backface-visibility:hidden]">
            {face(front, false)}
          </div>
          <div className="absolute inset-0 [backface-visibility:hidden] [transform:rotateY(180deg)]">
            {face(back, true)}
          </div>
        </div>
        <p className="pointer-events-none absolute bottom-2 font-mono text-[11px] uppercase tracking-wider text-ink/50">
          {deg < 90 ? "scroll to turn the card" : "two products, one platform"}
        </p>
      </div>
    </div>
  );
}
