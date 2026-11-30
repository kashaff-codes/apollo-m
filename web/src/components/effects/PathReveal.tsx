/**
 * Click path reveal: the home page opens out of a single line, the same daily
 * toxicity trace the console draws on its start page. Two paper panels part
 * along the line once it has drawn itself.
 *
 * Server-rendered CSS, so there is no flash of the page before it starts and
 * nothing to break if JavaScript is slow. A tiny inline script marks the visit,
 * so it plays once per browser session; it never plays under reduced motion,
 * and it never blocks clicks (pointer events pass straight through).
 */
// x 0-1000, y 0-200: drawn at its own aspect ratio, so the stroke is never stretched.
const TRACE =
  "0,180 60,170 110,190 170,165 220,175 280,185 330,160 390,170 440,150 500,165 550,175 610,155 660,145 720,160 770,135 820,120 860,130 900,105 930,85 960,70 980,50 1000,30";

export default function PathReveal() {
  return (
    <>
      <script
        dangerouslySetInnerHTML={{
          __html:
            "try{if(sessionStorage.getItem('apollo-intro'))document.documentElement.setAttribute('data-intro','seen');" +
            "else sessionStorage.setItem('apollo-intro','1')}catch(e){}",
        }}
      />
      <div className="intro" aria-hidden>
        <div className="intro-panel intro-top" />
        <div className="intro-panel intro-bottom" />
        <svg className="intro-trace" viewBox="0 0 1000 200">
          <polyline points={TRACE} pathLength={1} />
        </svg>
        <p className="intro-word">APOLLO-M</p>
      </div>
    </>
  );
}
