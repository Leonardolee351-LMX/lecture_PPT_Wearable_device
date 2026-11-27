# -*- coding: utf-8 -*-
"""v1.3 design pass: tokenized design-system overlay on top of verified v1.2 content.
Keeps all 53 slides, interactions and local assets. Replaces only the visual layer:
  - upgrade font stack (self-hosted Atkinson Hyperlegible + HarmonyOS Sans SC)
  - three-layer token system (primitive -> semantic -> component)
  - calmer, more deliberate type scale (drop brute-force 900/-0.05em)
  - restrained micro-interactions, visible focus, reduced-motion support
"""
import re, base64
from pathlib import Path

ROOT = Path(r'C:/Users/Administrator/WorkBuddy/2026-11-27-11-58-54')
SRC = ROOT / 'Health_by_Design_Lecture_v1_2.html'
OUT = ROOT / 'Health_by_Design_Lecture_v1_3.html'

s = SRC.read_text(encoding='utf-8')

# ---------------------------------------------------------------- font embedding
f400 = base64.b64encode((ROOT/'assets/fonts/Atkinson-latin-400.woff2').read_bytes()).decode()
f700 = base64.b64encode((ROOT/'assets/fonts/Atkinson-latin-700.woff2').read_bytes()).decode()

FONT_FACE = (
    "@font-face{font-family:'Atkinson';src:url(data:font/woff2;base64," + f400 + ") format('woff2');"
    "font-weight:400;font-style:normal;font-display:swap}"
    "@font-face{font-family:'Atkinson';src:url(data:font/woff2;base64," + f700 + ") format('woff2');"
    "font-weight:700 900;font-style:normal;font-display:swap}"
)

# ---------------------------------------------------------------- design system overlay
# Minimalism & Swiss Style — deliberate hierarchy, one system, equal edges, quiet motion.
OVERLAY = r"""
<style id="design-system-v13">
/* ============ PRIMITIVES ============ */
:root{
  /* brand primitives (Track Black / Volt Green / Warm White) */
  --p-ink:#181d18;
  --p-ink-soft:#394339;
  --p-paper:#f3f4ed;
  --p-paper-2:#e9ece3;
  --p-paper-3:#e4e8dc;
  --p-paper-4:#dfe4d7;
  --p-acid:#d8fa57;
  --p-acid-deep:#4f6300;      /* accessible accent on light */
  --p-dark:#19211b;
  --p-dark-2:#202b22;
  --p-dark-card:#2e3b30;
  --p-white:#f8f9f1;
  --p-line:#cbd0c4;
  --p-muted:#5c665b;
  /* type primitives */
  --p-font-head:'Atkinson','HarmonyOS Sans SC','Noto Sans CJK SC','Microsoft YaHei',sans-serif;
  --p-font-body:'HarmonyOS Sans SC','Atkinson','Noto Sans CJK SC','Microsoft YaHei',sans-serif;
  /* spacing primitives (4px base) */
  --sp-1:4px; --sp-2:8px; --sp-3:12px; --sp-4:16px;
  --sp-5:20px; --sp-6:24px; --sp-8:32px; --sp-10:40px;
  /* motion primitives */
  --dur-fast:140ms; --dur:220ms;
  --ease:cubic-bezier(.2,.7,.3,1);
}

/* ============ SEMANTIC ============ */
:root{
  --bg:var(--p-paper);
  --fg:var(--p-ink);
  --fg-muted:var(--p-muted);
  --hairline:var(--p-line);
  --accent:var(--p-acid);
  --accent-on-light:var(--p-acid-deep);
  --surface:var(--p-paper-2);
  --surface-2:var(--p-paper-3);
  --focus:#3b6e1f;
}
.slide.dark{
  --bg:var(--p-dark);
  --fg:var(--p-white);
  --fg-muted:#bdc9b8;
  --hairline:#48574a;
  --surface:var(--p-dark-2);
  --surface-2:#2f3b30;
  --accent-on-light:var(--p-acid);
  --focus:var(--p-acid);
}

/* ============ BASE ============ */
html,body{font-family:var(--p-font-body)}
.slide{background:var(--bg);color:var(--fg);padding:48px 72px 66px;gap:20px}
.slide.dark{background:var(--bg)}

/* --- typography: calm, deliberate, no brute-force weight --- */
h1,h2,h3,.cover-type,.chapter-word,.statement,.contacthero,.toc b{
  font-family:var(--p-font-head);
  font-variant-numeric:tabular-nums lining-nums;
}
h1{font-size:68px;line-height:1.1;letter-spacing:-.028em;font-weight:700}
h2{font-size:49px;line-height:1.2;letter-spacing:-.022em;font-weight:700}
h3{font-size:29px;line-height:1.22;letter-spacing:-.012em;font-weight:700}
p{line-height:1.55}
.lead{font-size:27px;line-height:1.5;font-weight:400}
.subtitle{font-size:23px;font-weight:400;margin-top:6px}
.eyebrow{font-size:14px;letter-spacing:.16em;font-weight:700}
.eyebrow,.small,.subtitle,.lead{color:var(--fg-muted)}
.accent,.dark .accent{color:var(--accent-on-light)}

/* chapter / cover numbers: expressive but no longer 900 weight + -.12em */
.chapter-no{font-size:210px;letter-spacing:-.06em;font-weight:700;line-height:.9;color:var(--accent-on-light);opacity:.9}
.chapter-word{font-size:104px;font-weight:700;letter-spacing:-.035em;line-height:1.02}
.chapter-word span,.cover-type span,.contacthero span{color:var(--accent-on-light)}
.cover-type{font-size:140px;font-weight:700;letter-spacing:-.035em;line-height:.95}
.statement{font-size:66px;font-weight:700;letter-spacing:-.03em;line-height:1.1}
.contacthero{font-size:92px;font-weight:700;letter-spacing:-.035em}
.toc b{font-size:46px;font-weight:700;color:var(--accent-on-light);letter-spacing:-.02em}

/* --- top bar --- */
.top{font-size:14px;letter-spacing:.14em;font-weight:700;padding-bottom:12px}
.top .brand{gap:12px}

/* --- surfaces: one card family, tokenized --- */
.cards article,.detail,.workgrid>div,.toc>div{
  background:var(--surface);
  border-top:2px solid var(--fg);
  padding:20px 22px;
  transition:transform var(--dur) var(--ease),background var(--dur) var(--ease);
}
.cards article .eyebrow{font-size:13px}
.cards p{font-size:22px;color:var(--fg-muted);line-height:1.45}
.detail{background:var(--surface)}
.detail p{color:var(--fg-muted)}
.detail h3{font-size:25px}
.case-evidence .detail h3{font-size:28px}
.case-evidence .detail p{font-size:23px}
.slide[data-level="01"] .heading h1{font-size:52px}

/* quiet hover: linked surfaces lift 2px (never tilt) */
.cards article:hover,.detail:hover{transform:translateY(-2px)}

/* --- takeaway / loopnote --- */
.takeaway{background:var(--surface-2);border-left:5px solid var(--accent-on-light);padding:14px 20px}
.takeaway b{font-size:12px;letter-spacing:.12em}
.takeaway span{font-size:23px;font-weight:600;line-height:1.4}
.dark .takeaway{background:var(--surface-2)}
.loopnote{background:var(--surface);border-color:var(--hairline)}

/* --- chain: consistent dark lanes, tokenized --- */
.chain>div{background:var(--p-dark-2);color:var(--p-white);padding:18px 20px}
.chain span{color:var(--p-acid)}
.chain small{color:#d3dbcc}

/* --- figures: no caption chatter; caption is a quiet source line --- */
.photo img{background:var(--p-paper-3)}
.photo figcaption,.diagram figcaption,.official figcaption{
  font-size:13px;color:var(--fg-muted);letter-spacing:.01em;padding-top:8px;line-height:1.4
}
.official figcaption{margin-top:6px}
.imageframe{background:#e1e5db}
.imageframe img{transition:transform var(--dur) var(--ease)}
.official:hover .imageframe img{transform:scale(1.02)}
.iot-wrap{background:var(--surface);border-color:var(--hairline)}
.iot-wrap .photo img{background:var(--p-paper)}
.iot-wrap figcaption{color:var(--fg-muted);font-size:13px}

/* --- footer: hairline, one source line --- */
.footer{border-top-color:var(--hairline);color:var(--fg-muted);font-size:12px}
.footer .num{font-weight:700}

/* --- buttons: one system, step on hover, press on click --- */
button,.dictlink{transition:transform var(--dur-fast) var(--ease),filter var(--dur-fast) var(--ease),background var(--dur-fast) var(--ease)}
.timer button,.actions button,.dictionary button,.filebutton,#revealGames,.dictlink{
  background:var(--accent);color:var(--p-ink);font-weight:700;border-radius:2px
}
button:hover:not(:disabled),.dictlink:hover{filter:brightness(1.06);transform:translateY(-1px)}
button:active:not(:disabled),.dictlink:active{transform:translateY(1px);filter:brightness(.96)}
.timer button[data-reset],.actions button[data-clear]{background:transparent;border:1px solid var(--hairline);color:var(--fg)}

/* --- visible focus ring for keyboard nav --- */
button:focus-visible,a:focus-visible,textarea:focus-visible,.dictlink:focus-visible{
  outline:3px solid var(--focus);outline-offset:3px;border-radius:2px
}

/* --- game wall: two-tone, still disciplined --- */
.gamewall>div{background:var(--p-dark-2);color:var(--p-white);font-weight:700}
.gamewall>div:nth-child(2n){background:var(--p-acid);color:var(--p-dark-2)}

/* --- progress / nav: quieter --- */
.progress{background:#344035}
.progress>div{background:var(--accent)}
#nav{background:#1b241de6;border-radius:4px}
#nav button{border-color:#657061}

/* --- hero entrance: one quiet entrance on load, then still --- */
.slide.active .cover-main>*,.slide.active .chapter-hero>*{animation:enter-up 520ms var(--ease) both}
@keyframes enter-up{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}

/* --- reduced motion: everything rests --- */
@media (prefers-reduced-motion:reduce){
  *,*::before,*::after{animation-duration:.001ms!important;animation-iteration-count:1!important;
    transition-duration:.001ms!important;scroll-behavior:auto!important}
  .cards article:hover,.detail:hover,button:hover,.dictlink:hover{transform:none}
}
</style>
"""

# ---------------------------------------------------------------- inject before </head>
# Insert font-face first, then overlay, right before </head> so it overrides v1.1 CSS.
inject = FONT_FACE + OVERLAY
if '</head>' in s:
    s = s.replace('</head>', inject + '\n</head>', 1)
else:
    # fall back: inject right after the last <style> block
    idx = s.rfind('</style>') + len('</style>')
    s = s[:idx] + '\n' + inject + s[idx:]

s = s.replace('Lecture V1.2', 'Lecture V1.3')
OUT.write_text(s, encoding='utf-8')

# ---------------------------------------------------------------- verify
slides = len(re.findall(r'<section class="slide', s))
hexes = re.findall(r'#[0-9a-fA-F]{3,8}\b', re.search(r'<style id="design-system-v13">(.*?)</style>', s, re.S).group(1))
missing = [p for p in re.findall(r'src="(assets/[^"]+)"', s) if not (ROOT/p).exists()]
print('written', OUT.name, f'({len(s)//1024} KB)')
print('slides', slides, '| overlay tokens/hexes', len(hexes), '(primitives only)')
print('missing local images:', missing)
print('font-face embedded:', s.count("data:font/woff2;base64"))
