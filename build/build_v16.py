# -*- coding: utf-8 -*-
"""v1.6: brand/product case system for chapter-one case studies."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
SRC = ROOT / 'Health_by_Design_Lecture_v1_5.html'
DST = ROOT / 'Health_by_Design_Lecture_v1_6.html'
s = SRC.read_text(encoding='utf-8')

case_map = [
    ('Lingo —', 'lingo'),
    ('Muse 2 —', 'muse'),
    ('Sword Health / Move —', 'sword'),
    ('Sword —', 'sword'),
    ('ChewBit —', 'chewbit'),
    ('GER Mood Sweater —', 'ger'),
]

count = {'n': 0}


def add_case(m):
    tag = m.group(0)
    tm = re.search(r'data-title="([^"]*)"', tag)
    if not tm or 'data-level="01"' not in tag:
        return tag
    for prefix, case in case_map:
        if tm.group(1).startswith(prefix):
            count['n'] += 1
            return tag.replace('data-level="01"', 'data-level="01" data-case="%s"' % case, 1)
    return tag


s = re.sub(r'<section class="slide[^>]*>', add_case, s)
if count['n'] != 12:
    raise SystemExit('expected 12 case slides, tagged %d' % count['n'])

css = '''
<style id="v16-case-brand-system">
/* ============================================================
   CASE IDENTITY — each chapter-one case gets its own brand code
   ============================================================ */
.slide[data-case="lingo"]   {--case:#6d4fd8;--case-soft:#ebe6fb;--case-mark:"L";--case-label:"LINGO / ABBOTT"}
.slide[data-case="muse"]    {--case:#b45468;--case-soft:#f7e8ea;--case-mark:"M";--case-label:"MUSE 2 / INTERAXON"}
.slide[data-case="sword"]   {--case:#176b7a;--case-soft:#e2f0f2;--case-mark:"S";--case-label:"SWORD HEALTH"}
.slide[data-case="chewbit"] {--case:#a98216;--case-soft:#f7f0d8;--case-mark:"C";--case-label:"CHWBIT / SIGGRAPH 2025"}
.slide[data-case="ger"]     {--case:#bd653c;--case-soft:#f7eadf;--case-mark:"G";--case-label:"GER / SENSOREE"}

/* quiet brand glow behind every case page */
.slide[data-case]::after{
  content:'';position:absolute;inset:0;z-index:0;pointer-events:none;
  background:radial-gradient(ellipse 40% 44% at 88% 4%,color-mix(in srgb,var(--case) 13%,transparent),transparent 72%);
}

/* brand lockup: monogram + product title + label chip */
.slide[data-case] .heading h1{
  display:flex;align-items:center;gap:13px;font-size:47px;line-height:1.12;
}
.slide[data-case] .heading h1::before{
  content:var(--case-mark);flex:none;width:44px;height:44px;display:grid;place-items:center;
  background:var(--case);color:#fff;font-family:var(--p-font-head);font-size:27px;
  font-weight:800;line-height:1;letter-spacing:0;border-radius:2px;box-shadow:0 3px 0 rgba(0,0,0,.16);
}
.slide[data-case] .heading .subtitle{
  display:flex;align-items:center;justify-content:space-between;gap:12px;
  font-size:17px;margin-top:7px;
}
.slide[data-case] .heading .subtitle::after{
  content:var(--case-label);flex:none;font-family:var(--p-font-head);font-size:10px;
  font-weight:800;letter-spacing:.13em;color:var(--case);
  border:1px solid var(--case);padding:4px 8px;border-radius:2px;white-space:nowrap;
}
.slide[data-case] .top .brand{border-left:4px solid var(--case);padding-left:9px}
.slide[data-case] .top .kind{color:var(--case)}
.slide[data-case] .content{gap:18px}

/* product-grade information cards: brand spine + tinted surface */
.slide[data-case] .detail{
  border-top:0;border-left:4px solid var(--case);
  background:linear-gradient(95deg,var(--case-soft) 0%,var(--surface) 68%);
  padding:13px 18px;
}
.slide[data-case] .detail .eyebrow{color:var(--case);font-weight:800;letter-spacing:.12em}
.slide[data-case] .detail h3{color:var(--p-ink);line-height:1.2}
.slide[data-case] .case-evidence .detail{padding:18px 20px;min-height:224px}
.slide[data-case] .case-text{gap:12px}

/* product photography: studio ground + label + real shadow */
.slide[data-case] .case-layout{grid-template-columns:.96fr 1.04fr;gap:34px}
.slide[data-case] .case-layout figure{position:relative;min-width:0}
.slide[data-case] .case-layout .imageframe{
  background:radial-gradient(ellipse 82% 72% at 50% 26%,#ffffff 0%,var(--case-soft) 100%);
  border:1px solid var(--hairline);
  box-shadow:inset 0 0 0 6px rgba(255,255,255,.58),0 14px 32px rgba(24,32,22,.10);
}
.slide[data-case] .case-layout .imageframe img{
  padding:10px;filter:drop-shadow(0 10px 16px rgba(0,0,0,.20));
}
.slide[data-case] .case-layout .imageframe::before{
  content:"OFFICIAL PRODUCT IMAGE";position:absolute;top:12px;left:12px;z-index:2;
  background:var(--case);color:#fff;font-size:9px;font-weight:800;letter-spacing:.15em;
  padding:5px 8px;border-radius:2px;
}
.slide[data-case] .case-layout figcaption{
  font-size:12px;color:var(--fg-muted);border-top:1px solid var(--hairline);
  padding-top:7px;margin-top:8px;line-height:1.3;
}
/* GER uses a plain figure, keep the same studio treatment */
.slide[data-case="ger"] .case-layout figure.photo{
  display:flex;flex-direction:column;justify-content:center;
  background:radial-gradient(ellipse 82% 72% at 50% 26%,#ffffff 0%,var(--case-soft) 100%);
  border:1px solid var(--hairline);padding:14px;
  box-shadow:inset 0 0 0 6px rgba(255,255,255,.58),0 14px 32px rgba(24,32,22,.10);
}
.slide[data-case="ger"] .case-layout figure.photo img{
  height:398px;object-fit:contain;filter:drop-shadow(0 10px 16px rgba(0,0,0,.20));
}
/* ChewBit poster on the case-study page */
.slide[data-case="chewbit"] .split.case figure.photo.poster{
  position:relative;background:var(--case-soft);border:1px solid var(--hairline);
  padding:12px;box-shadow:0 14px 32px rgba(24,32,22,.10);
}
.slide[data-case="chewbit"] .split.case .photo.poster img{
  height:398px;object-fit:contain;filter:drop-shadow(0 8px 14px rgba(0,0,0,.16));
}
.slide[data-case="chewbit"] .split.case .eyebrow.accent{color:var(--case)}
.slide[data-case="chewbit"] .split.case figure figcaption{
  font-size:12px;color:var(--fg-muted);border-top:1px solid var(--hairline);
  padding-top:7px;margin-top:6px;
}
</style>
'''
if '</head>' not in s:
    raise SystemExit('no head')
s = s.replace('</head>', css + '</head>', 1)
DST.write_text(s, encoding='utf-8')
print('wrote', DST.name, len(s), 'chars; tagged', count['n'], 'slides')
