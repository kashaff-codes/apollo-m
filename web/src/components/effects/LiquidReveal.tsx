"use client";

import { useEffect, useRef } from "react";

/**
 * Liquid cursor reveal: the calm summary sits on top; wherever the cursor moves,
 * it melts away to show what is underneath. Soft, fading blobs give the liquid
 * edge. Before anyone touches it, a slow figure-eight shows that it can be done.
 */
export default function LiquidReveal({
  top,
  under,
  topLabel,
  underLabel,
}: {
  top: string;
  under: string;
  topLabel: string;
  underLabel: string;
}) {
  const ref = useRef<HTMLCanvasElement>(null);

  useEffect(() => {
    const canvas = ref.current;
    if (!canvas) return;
    const ctx = canvas.getContext("2d");
    if (!ctx) return;
    const reduce = window.matchMedia(
      "(prefers-reduced-motion: reduce)",
    ).matches;
    const img = new Image();
    img.src = top;

    let w = 0,
      h = 0,
      dpr = 1;
    const size = () => {
      const r = canvas.getBoundingClientRect();
      dpr = Math.min(window.devicePixelRatio || 1, 2);
      w = r.width;
      h = r.height;
      canvas.width = Math.round(w * dpr);
      canvas.height = Math.round(h * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    };
    size();

    type Blob = { x: number; y: number; r: number; life: number };
    const blobs: Blob[] = [];
    let last: { x: number; y: number } | null = null;
    let touched = false;
    const add = (x: number, y: number, r = 70) => {
      if (last) {
        // fill the gap between pointer events so fast strokes stay continuous
        const dx = x - last.x,
          dy = y - last.y;
        const steps = Math.min(12, Math.ceil(Math.hypot(dx, dy) / 18));
        for (let i = 1; i <= steps; i++)
          blobs.push({
            x: last.x + (dx * i) / steps,
            y: last.y + (dy * i) / steps,
            r,
            life: 1,
          });
      } else blobs.push({ x, y, r, life: 1 });
      last = { x, y };
      if (blobs.length > 600) blobs.splice(0, blobs.length - 600);
    };
    const onMove = (e: PointerEvent) => {
      const r = canvas.getBoundingClientRect();
      touched = true;
      add(e.clientX - r.left, e.clientY - r.top);
    };
    const onLeave = () => (last = null);
    canvas.addEventListener("pointermove", onMove);
    canvas.addEventListener("pointerleave", onLeave);
    window.addEventListener("resize", size);

    const draw = () => {
      ctx.globalCompositeOperation = "source-over";
      ctx.clearRect(0, 0, w, h);
      if (img.complete && img.naturalWidth) {
        // cover-fit
        const s = Math.max(w / img.naturalWidth, h / img.naturalHeight);
        const iw = img.naturalWidth * s,
          ih = img.naturalHeight * s;
        ctx.drawImage(img, (w - iw) / 2, (h - ih) / 2, iw, ih);
      }
      ctx.globalCompositeOperation = "destination-out";
      for (const b of blobs) {
        const r = b.r * (0.55 + b.life * 0.45);
        const g = ctx.createRadialGradient(b.x, b.y, 0, b.x, b.y, r);
        g.addColorStop(0, `rgba(0,0,0,${0.9 * b.life})`);
        g.addColorStop(0.6, `rgba(0,0,0,${0.55 * b.life})`);
        g.addColorStop(1, "rgba(0,0,0,0)");
        ctx.fillStyle = g;
        ctx.beginPath();
        ctx.arc(b.x, b.y, r, 0, Math.PI * 2);
        ctx.fill();
      }
      ctx.globalCompositeOperation = "source-over";
    };

    let raf = 0,
      t = 0,
      visible = true;
    const io = new IntersectionObserver(([e]) => {
      visible = e.isIntersecting;
      if (visible && !reduce) run();
    });
    io.observe(canvas);

    const run = () => {
      cancelAnimationFrame(raf);
      const step = () => {
        if (!visible) return;
        t += 0.012;
        if (!touched) {
          // idle hint: a slow figure-eight through the middle
          add(
            w / 2 + Math.sin(t) * w * 0.3,
            h / 2 + Math.sin(t * 2) * h * 0.22,
            58,
          );
        }
        for (const b of blobs) b.life -= 0.012;
        while (blobs.length && blobs[0].life <= 0) blobs.shift();
        draw();
        raf = requestAnimationFrame(step);
      };
      raf = requestAnimationFrame(step);
    };

    img.onload = () => draw();
    if (!reduce) run();

    return () => {
      cancelAnimationFrame(raf);
      io.disconnect();
      canvas.removeEventListener("pointermove", onMove);
      canvas.removeEventListener("pointerleave", onLeave);
      window.removeEventListener("resize", size);
    };
  }, [top]);

  return (
    <div className="relative aspect-[1600/987] w-full overflow-hidden rounded-2xl bg-card ring-1 ring-ink/10">
      {/* eslint-disable-next-line @next/next/no-img-element */}
      <img
        src={under}
        alt={underLabel}
        className="absolute inset-0 h-full w-full object-cover"
      />
      <canvas
        ref={ref}
        className="absolute inset-0 h-full w-full cursor-crosshair touch-pan-y"
        role="img"
        aria-label={`${topLabel}. Move the cursor over it to reveal: ${underLabel}.`}
      />
      <span className="pointer-events-none absolute left-3 top-3 rounded-full bg-paper/90 px-3 py-1 font-mono text-[11px] text-ink/70 ring-1 ring-ink/10">
        on the surface: {topLabel}
      </span>
      <span className="pointer-events-none absolute bottom-3 right-3 rounded-full bg-night/85 px-3 py-1 font-mono text-[11px] text-white">
        underneath: {underLabel}
      </span>
    </div>
  );
}
