import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "Privacy — APOLLO-M",
  description: "What APOLLO-M and CEREBRO collect, why, and how to remove it.",
};

/** Plain privacy notice; Google requires one before the sign-in app can be published. */
export default function PrivacyPage() {
  const h2 = "mt-8 font-serif text-2xl tracking-tight";
  const p = "mt-3 leading-relaxed text-ink/80";
  return (
    <article className="mx-auto max-w-2xl py-6">
      <h1 className="font-serif text-4xl tracking-tight">Privacy</h1>
      <p className="mt-2 text-sm text-ink/60">
        APOLLO-M and CEREBRO, Final Year Project, Bahria University Karachi.
        Last updated 30 November 2026.
      </p>

      <h2 className={h2}>Your account</h2>
      <p className={p}>
        When you create an account we store your email address and display name.
        If you sign in with Google we receive only your name, email address and
        profile picture; we never see your Google password. Passwords for email
        accounts are handled by Supabase Auth and are stored hashed.
      </p>

      <h2 className={h2}>What we record while you use it</h2>
      <p className={p}>
        Sign-ins, sign-outs, the pages and corpora you open, Topic watch
        searches and explanation requests are written to an activity log on your
        account, so administrators can see how the system is used. You can only
        read your own records; administrators can read all of them.
      </p>

      <h2 className={h2}>Reddit data</h2>
      <p className={p}>
        The community measurements come from public Reddit comments obtained
        through Arctic Shift. We publish only community-level and daily
        aggregates. No comment text or usernames are stored in our public code
        repository, and authors are kept only as salted, irreversible codes for
        counting who leaves a community.
      </p>

      <h2 className={h2}>CEREBRO and Gmail</h2>
      <p className={p}>
        If you connect Gmail to CEREBRO, it asks for read-only access and reads
        messages only when you ask it to scan them. Google&apos;s access tokens
        are stored encrypted on our server, never sent to your browser, and
        revoked at Google when you disconnect. We cannot send, delete or change
        your email.
      </p>

      <h2 className={h2}>Sharing</h2>
      <p className={p}>
        We do not sell or share your data. It is processed by the services that
        run the system: Supabase (accounts and data), Vercel and Render
        (hosting) and Anthropic (written explanations of numbers that were
        already computed; no account details are sent).
      </p>

      <h2 className={h2}>Removing your data</h2>
      <p className={p}>
        To have your account and its activity deleted, open an issue on the
        project&apos;s GitHub repository (github.com/kashaff-codes/apollo-m) and
        we will remove it.
      </p>
    </article>
  );
}
