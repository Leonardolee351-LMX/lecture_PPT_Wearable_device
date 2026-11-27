# -*- coding: utf-8 -*-
"""v1.4 visual system: jade/acid visual language from reference images.
Layers on top of verified v1.3 content. No DOM/layout changes -> no overflow risk.
  - jade/acid green ramp tokens (3-layer)
  - grain + radial glow + fine grid + concentric rings + crosshair HUD
  - applied per page-kind so case pages stay calm, structural pages get visual moments
"""
import re, urllib.parse
from pathlib import Path

ROOT = Path(r'C:/Users/Administrator/WorkBuddy/2026-11-27-11-58-54')
SRC = ROOT / 'Health_by_Design_Lecture_v1_3.html'
OUT = ROOT / 'Health_by_Design_Lecture_v1_4.html'
s = SRC.read_text(encoding='utf-8')

def uri(svg):
    return 'data:image/svg+xml,' + urllib.parse.quote(svg)

GRAIN = uri("<svg xmlns='http://www.w3.org/2000/svg' width='160' height='160'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='3' stitchTiles='stitch'/><feColorMatrix type='saturate' values='0'/></filter><rect width='100%' height='100%' filter='url(%23n)' opacity='0.55'/></svg>")
RINGS = uri("<svg xmlns='http://www.w3.org/2000/svg' width='800' height='800'><g fill='none' stroke='%23d8fa57'><circle cx='400' cy='400' r='110' stroke-opacity='.16'/><circle cx='400' cy='400' r='200' stroke-opacity='.12'/><circle cx='400' cy='400' r='300' stroke-opacity='.08'/><circle cx='400' cy='400' r='390' stroke-opacity='.05'/></g></svg>")

OVERLAY = r"""
<style id="visual-system-v14">
/* ============================================================
   PRIMITIVES — jade/acid ramp derived from reference images
   ============================================================ */
:root{
  --p-jade-050:#B7E5BA;
  --p-jade-200:#5CA87C;
  --p-jade-500:#288760;
  --p-jade-700:#1A5140;
  --p-acid:#d8fa57;
  --p-ink:#181d18;
  --p-paper:#f3f4ed;
  --p-dark:#19211b;
  --p-dark-2:#202b22;

  /* decorative assets */
  --tex-grain:url(""" + GRAIN + r""");
  --tex-rings:url(""" + RINGS + r""");

  /* grid line primitives */
  --grid-line:rgba(92,168,124,.10);
  --grid-size:64px;
}

/* ============================================================
   SEMANTIC — visual tokens mapped to primitives
   ============================================================ */
:root{
  --v-accent:var(--p-acid);
  --v-accent-quiet:var(--p-jade-500);
  --v-grain-opacity:.16;
  --v-grid:var(--grid-line);
  --v-glow-a:rgba(216,250,87,.16);
  --v-glow-b:rgba(92,168,124,.14);
  --v-surface:var(--p-paper);
}
.slide.dark{
  --v-accent:var(--p-acid);
  --v-accent-quiet:var(--p-jade-200);
  --v-grain-opacity:.20;
  --v-grid:rgba(183,229,186,.14);
  --v-glow-a:rgba(216,250,87,.20);
  --v-glow-b:rgba(92,168,124,.20);
  --v-surface:var(--p-dark);
}

/* ============================================================
   GRAIN — one fixed overlay per slide, below content, non-interactive.
   Drawn with background-image so it never affects layout or edges.
   ============================================================ */
.slide{
  background-image:
    radial-gradient(ellipse 60% 55% at 88% 8%, var(--v-glow-a), transparent 62%),
    radial-gradient(ellipse 50% 50% at 6% 92%, var(--v-glow-b), transparent 60%),
    var(--tex-grain);
  background-size:auto,auto,160px 160px;
  background-repeat:no-repeat,no-repeat,repeat;
  background-blend-mode:normal,normal,soft-light;
}
.slide.dark{
  background-image:
    radial-gradient(ellipse 65% 60% at 86% 10%, var(--v-glow-a), transparent 62%),
    radial-gradient(ellipse 55% 55% at 4% 94%, var(--v-glow-b), transparent 62%),
    var(--tex-grain);
  background-size:auto,auto,160px 160px;
  background-repeat:no-repeat,no-repeat,repeat;
  background-blend-mode:normal,normal,overlay;
}

/* grain opacity guard: keep texture quiet, never muddy the type */
.slide::before{
  content:'';position:absolute;inset:0;pointer-events:none;z-index:0;
  background:var(--tex-grain);opacity:var(--v-grain-opacity);mix-blend-mode:soft-light;
}
.slide.dark::before{mix-blend-mode:overlay}
/* keep all real content above decoration */
.slide>*{position:relative;z-index:1}

/* ============================================================
   STRUCTURAL PAGES — visual moments: chapter / opening / closing.
   Concentric rings anchored bottom-right, clipped by slide overflow.
   ============================================================ */
.slide[data-kind="OPENING"],
.slide[data-kind="CHAPTER"],
.slide[data-kind="CLOSING"],
.slide[data-kind="INTERMISSION"]{
  background-image:
    radial-gradient(ellipse 70% 65% at 82% 18%, var(--v-glow-a), transparent 60%),
    radial-gradient(ellipse 60% 60% at 10% 88%, var(--v-glow-b), transparent 62%),
    var(--tex-grain);
}
.slide[data-kind="OPENING"]::after,
.slide[data-kind="CHAPTER"]::after,
.slide[data-kind="CLOSING"]::after,
.slide[data-kind="INTERMISSION"]::after{
  content:'';position:absolute;pointer-events:none;z-index:0;
  right:-140px;bottom:-190px;width:820px;height:820px;
  background:var(--tex-rings) center/contain no-repeat;
  opacity:.9;
}

/* ============================================================
   METHODOLOGY / LIBRARY / WORKSPACE — fine grid + crosshair tick,
   referencing the scientific-HUD language of source images.
   ============================================================ */
.slide[data-kind="METHODOLOGY"],
.slide[data-kind="KNOWLEDGE LIBRARY"],
.slide[data-kind="RESOURCE LIBRARY"],
.slide[data-kind="HANDS-ON WORKSPACE"],
.slide[data-kind="BACKGROUND"]{
  background-image:
    linear-gradient(var(--v-grid) 1px,transparent 1px),
    linear-gradient(90deg,var(--v-grid) 1px,transparent 1px),
    radial-gradient(ellipse 55% 50% at 90% 6%,var(--v-glow-a),transparent 60%),
    var(--tex-grain);
  background-size:var(--grid-size) var(--grid-size),var(--grid-size) var(--grid-size),auto,160px 160px;
  background-repeat:repeat,repeat,no-repeat,repeat;
  background-blend-mode:normal,normal,normal,soft-light;
}

/* crosshair tick on the eyebrow of technical pages — quiet, not a caption */
.slide[data-kind="METHODOLOGY"] .eyebrow::before,
.slide[data-kind="KNOWLEDGE LIBRARY"] .eyebrow::before,
.slide[data-kind="RESOURCE LIBRARY"] .eyebrow::before{
  content:'+';color:var(--v-accent-quiet);font-family:var(--p-font-head);
  font-weight:700;margin-right:10px;opacity:.85;
}

/* ============================================================
   CASE PAGES — stay calm: only faint glow + grain, images are the hero.
   Color chip under the case eyebrow = jade ramp accent.
   ============================================================ */
.slide[data-kind="CASE STUDY"] .eyebrow::after,
.slide[data-kind="CASE DECONSTRUCTION"] .eyebrow::after,
.slide[data-kind="EXTENSION"] .eyebrow::after{
  content:'';display:inline-block;width:9px;height:9px;border-radius:50%;
  background:var(--v-accent);margin-left:10px;vertical-align:middle;
  box-shadow:14px 0 0 var(--p-jade-200),28px 0 0 var(--p-jade-500);
  opacity:.8;
}

/* ============================================================
   TYPE RAMP — small refinement on top of v1.3:
   keep headings calm, add a hairline rule under chapter numbers.
   ============================================================ */
.chapter-no{position:relative}
.chapter-no::after{
  content:'';position:absolute;left:0;bottom:-8px;width:120px;height:3px;
  background:var(--v-accent);opacity:.7;
}
.slide[data-kind="CHAPTER"] .chapter-word span{color:var(--v-accent)}

/* ============================================================
   MOTION — nothing new animates on structural decoration;
   hover stays the only motion, reduced-motion already global.
   ============================================================ */
</style>
"""

if '</head>' in s:
    s = s.replace('</head>', OVERLAY + '\n</head>', 1)
else:
    idx = s.rfind('</style>') + len('</style>')
    s = s[:idx] + '\n' + OVERLAY + s[idx:]

s = s.replace('Lecture V1.3', 'Lecture V1.4')
OUT.write_text(s, encoding='utf-8')

slides = len(re.findall(r'<section class="slide', s))
missing = [p for p in re.findall(r'src="(assets/[^"]+)"', s) if not (ROOT/p).exists()]
print('written', OUT.name, f'({len(s)//1024} KB)')
print('slides', slides, '| missing images', missing)
print('overlay', len(OVERLAY), 'chars | grain uri', len(GRAIN), '| rings uri', len(RINGS))
