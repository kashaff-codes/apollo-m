"use client";

import { useEffect, useRef } from "react";

/**
 * Particle disintegration: a slowly turning "community" of ~2,000 members,
 * coloured like the alert bands. The cursor tears through it; every particle is
 * on a spring, so the community pulls itself back together. That is the whole
 * project in one gesture: a community coming apart, and recovering.
 *
 * Canvas 2D (no WebGL), paused when off screen, a single still frame for
 * visitors who prefer reduced motion.
 */
const COLOURS = [
  ["#6e4dc9", 0.62],
  ["#a58cf0", 0.14],
  ["#e8a317", 0.12],
  ["#d9692a", 0.07],
  ["#b3261e", 0.05],
] as const;

type P = {
  x: number;
  y: number;
  z: number;
  ox: number;
  oy: number;
  vx: number;
  vy: number;
  c: string;
};

export default function CommunityParticles({
  count = 2000,
}: {
  count?: number;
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
    const small = window.innerWidth < 640;
    const n = small ? Math.round(count * 0.45) : count;

    // Points spread evenly over a sphere (golden-angle spiral).
    const pts: P[] = [];
    const golden = Math.PI * (3 - Math.sqrt(5));
    for (let i = 0; i < n; i++) {
      const y = 1 - (i / (n - 1)) * 2;
      const r = Math.sqrt(1 - y * y);
      const t = golden * i;
      let pick = Math.random();
      let c: string = COLOURS[0][0];
      for (const [col, w] of COLOURS) {
        if ((pick -= w) <= 0) {
          c = col;
          break;
        }
      }
      pts.push({
        x: Math.cos(t) * r,
        y,
        z: Math.sin(t) * r,
        ox: 0,
        oy: 0,
        vx: 0,
        vy: 0,
        c,
      });
    }

    let w = 0,
      h = 0,
      dpr = 1;
    const size = () => {
      const rect = canvas.getBoundingClientRect();
      dpr = Math.min(window.devicePixelRatio || 1, 2);
      w = rect.width;
      h = rect.height;
      canvas.width = Math.round(w * dpr);
      canvas.height = Math.round(h * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    };
    size();

    const mouse = { x: -1e4, y: -1e4, active: false };
    const onMove = (e: PointerEvent) => {
      const r = canvas.getBoundingClientRect();
      mouse.x = e.clientX - r.left;
      mouse.y = e.clientY - r.top;
      mouse.active = true;
    };
    const onLeave = () => {
      mouse.active = false;
      mouse.x = mouse.y = -1e4;
    };
    canvas.addEventListener("pointermove", onMove);
    canvas.addEventListener("pointerleave", onLeave);
    window.addEventListener("resize", size);

    let angle = 0;
    let raf = 0;
    let visible = true;
    const io = new IntersectionObserver(([e]) => {
      visible = e.isIntersecting;
      if (visible && !reduce) loop();
    });
    io.observe(canvas);

    const frame = () => {
      ctx.clearRect(0, 0, w, h);
      const R = Math.min(w, h) * 0.38;
      const cx = w / 2,
        cy = h / 2;
      const ca = Math.cos(angle),
        sa = Math.sin(angle);
      const tilt = 0.35,
        ct = Math.cos(tilt),
        st = Math.sin(tilt);
      const order: [number, number, number, P][] = [];
      for (const p of pts) {
        // rotate around y, then tilt around x
        const x1 = p.x * ca + p.z * sa;
        const z1 = -p.x * sa + p.z * ca;
        const y1 = p.y * ct - z1 * st;
        const z2 = p.y * st + z1 * ct;
        const persp = 1 / (1.9 - z2 * 0.6);
        let sx = cx + x1 * R * persp * 1.25;
        let sy = cy + y1 * R * persp * 1.25;
        // cursor pushes particles away; springs pull them home
        const dx = sx + p.ox - mouse.x,
          dy = sy + p.oy - mouse.y;
        const d2 = dx * dx + dy * dy,
          rad = 95;
        if (d2 < rad * rad) {
          const d = Math.sqrt(d2) || 1;
          const f = (1 - d / rad) * 6.5;
          p.vx += (dx / d) * f;
          p.vy += (dy / d) * f;
        }
        p.vx += -p.ox * 0.045;
        p.vy += -p.oy * 0.045;
        p.vx *= 0.88;
        p.vy *= 0.88;
        p.ox += p.vx;
        p.oy += p.vy;
        sx += p.ox;
        sy += p.oy;
        order.push([z2, sx, sy, p]);
      }
      order.sort((a, b) => a[0] - b[0]);
      for (const [z, sx, sy, p] of order) {
        const depth = (z + 1) / 2;
        ctx.globalAlpha = 0.25 + depth * 0.75;
        ctx.fillStyle = p.c;
        const s = 0.8 + depth * 1.9;
        ctx.beginPath();
        ctx.arc(sx, sy, s, 0, Math.PI * 2);
        ctx.fill();
      }
      ctx.globalAlpha = 1;
    };

    const loop = () => {
      cancelAnimationFrame(raf);
      const step = () => {
        if (!visible) return;
        angle += 0.0032;
        frame();
        raf = requestAnimationFrame(step);
      };
      raf = requestAnimationFrame(step);
    };

    if (reduce) frame();
    else loop();

    return () => {
      cancelAnimationFrame(raf);
      io.disconnect();
      canvas.removeEventListener("pointermove", onMove);
      canvas.removeEventListener("pointerleave", onLeave);
      window.removeEventListener("resize", size);
    };
  }, [count]);

  return (
    <canvas
      ref={ref}
      className="h-full w-full cursor-crosshair touch-pan-y"
      role="img"
      aria-label="A community of about two thousand members drawn as a turning globe of dots. Moving the cursor scatters them; they pull back together."
    />
  );
}
