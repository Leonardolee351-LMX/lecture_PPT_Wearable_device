# -*- coding: utf-8 -*-
"""V1.12 — based on V1.10 (QR-fixed baseline). V1.11 live-tag-wall is CANCELLED."""
import re, os, sys

BASE = 'Health_by_Design_Lecture_v1_10.html'
OUT  = 'Health_by_Design_Lecture_v1_12.html'
html = open(BASE, encoding='utf-8').read()

parts = re.split(r'(?=<section class="slide)', html)
head, S = parts[0], parts[1:]
assert len(S) == 53, len(S)

def page(n):            # 1-based
    return S[n-1]
def setpage(n, s):
    S[n-1] = s
def rep(n, old, new, cnt=1):
    s = page(n)
    assert old in s, 'P%d missing: %s' % (n, old[:70])
    s = s.replace(old, new, cnt)
    setpage(n, s)

def swap_figure(n, src, new_html):
    """Replace the single <figure> on page n that contains src."""
    s = page(n)
    figs = [m for m in re.finditer(r'<figure\b[^>]*>.*?</figure>', s, re.S) if src in m.group(0)]
    assert len(figs) == 1, 'P%d figure %s -> %d hits' % (n, src, len(figs))
    m = figs[0]
    setpage(n, s[:m.start()] + new_html + s[m.end():])

# ---------------------------------------------------------------- official URLs
LINGO   = 'https://www.hellolingo.com/'
MUSE    = 'https://choosemuse.com/products/muse-2'
SWORD   = 'https://sword.com/solutions/move'
SWORDH  = 'https://www.swordhealth.com/'
CHEW    = 'https://neoluxqq.github.io/assets/pdf/ChewBit-20251215.pdf'
GER     = 'https://www.sensoree.com/artifacts/ger-mood-sweater/'
APPLE   = 'https://www.apple.com/apple-vision-pro/specs/'
OURA    = 'https://ouraring.com/'
POKE    = 'https://www.pokemonsleep.net/en/'
NIN     = 'https://nintendoswitchsports.nintendo.com/'
PORT    = 'https://leonardolee351-lmx.github.io/Leonardo_Portfolio_2026/index.html'
ABOUT   = 'https://leonardolee351-lmx.github.io/Leonardo_Portfolio_2026/about.html'

# ---------------------------------------------------------------- 1. P2 speaker bio
rep(2, '<b>2025 研究生院毕业秀《序章》</b><span>交互开发负责人</span>',
       '<b>毕业秀 CO-EVO</b><span>《序章》程序开发负责人</span>')
rep(2, '<div class="heading"><h1>黎铭晞 / Leonardo Li</h1></div>',
       '<div class="heading"><h1>黎铭晞 / Leonardo Li</h1>'
       '<div class="v112-actions">'
       '<a class="v112-btn primary" href="%s" target="_blank" rel="noopener"><small>PORTFOLIO / 个人网站</small>个人网站 ↗</a>'
       '<a class="v112-btn" href="%s" target="_blank" rel="noopener"><small>ABOUT / 关于我</small>About ↗</a>'
       '</div></div>' % (PORT, ABOUT))
rep(2, '<a href="%s" rel="noopener" target="_blank">个人网站 ↗ ↗</a> &nbsp;·&nbsp; <a href="%s" rel="noopener" target="_blank">About ↗ ↗</a> &nbsp;·&nbsp; 履历与奖项由讲者提供' % (PORT, ABOUT),
       '履历与奖项由讲者提供 &nbsp;·&nbsp; 右上角按钮直达个人网站与 About')
rep(2, '2025 研究生院毕业秀《序章》交互开发负责人', '毕业秀 CO-EVO《序章》程序开发负责人')

# ---------------------------------------------------------------- 2. LEVEL / LV.x gamified numbering
LVMAP = {'00':'LV.0', '01':'LV.1', '02':'LV.2', '03':'LV.3', '999':'LV.999'}
for s in S:
    pass
for i in range(53):
    s = S[i]
    s = re.sub(r'HEALTH BY DESIGN / LEVEL (\d+)',
               lambda m: 'HEALTH BY DESIGN / ' + LVMAP.get(m.group(1), 'LV.'+m.group(1)), s)
    s = re.sub(r'(<div class="statement">)(\d{1,3})(</div>)',
               lambda m: m.group(1) + LVMAP.get(m.group(2), 'LV.'+m.group(2)) + m.group(3), s)
    s = re.sub(r'(<div class="eyebrow accent">LEVEL )(\d+)( / )',
               lambda m: m.group(1) + m.group(2) + ' / ' + LVMAP.get(m.group(2), 'LV.'+m.group(2)) + ' ', s)
    s = re.sub(r'(<p class="subtitle">)(0[1-4] / )', lambda m: m.group(1) + 'LV.1 · ' + m.group(2), s)
    S[i] = s
# TOC numbers
rep(3, '<b>00</b><span>开场与导入</span>', '<b>LV.0</b><span>开场与导入</span>')
for a, b in [('01','LV.1'),('02','LV.2'),('03','LV.3'),('999','LV.999')]:
    rep(3, '<header><b>%s</b>' % a, '<header><b>%s</b>' % b)
rep(3, '<p class="toc-hint">大章节 / 小章节 · 点击小章节跳转</p>',
       '<p class="toc-hint">LEVEL MAP 闯关路线 &nbsp;·&nbsp; LV.0 → LV.999 &nbsp;·&nbsp; 大章节 / 小章节 · 点击小章节跳转</p>')
# P1 cover track mark
rep(1, '<div class="track-mark">01 / 02 / 03<br/>→ CREATE</div>',
       '<div class="track-mark">LV.1 / LV.2 / LV.3<br/>→ CREATE</div>')
# G-key navigation groups
for a, b in [("'00'", "'LV.0'"), ("'01'", "'LV.1'"), ("'02'", "'LV.2'"), ("'03'", "'LV.3'"), ("'999'", "'LV.999'")]:
    # only the group-leading entries, pattern: [['00','开场...  /  ['01','挖掘...
    html = html  # nav is in the tail of last section, handled below
# nav lives in S[52] tail
S[52] = re.sub(r"\['(\d{1,3})','(开场与导入|挖掘身边的健康场景|可穿戴设备中的人机交互|可迁移的游戏化机制|你被强化了，快上！)'",
               lambda m: "['%s','%s'" % (LVMAP.get(m.group(1),'LV.'+m.group(1)), m.group(2)), S[52])

# ---------------------------------------------------------------- 3. Sword Health 体系
rep(6, '<h3>Sword / Move</h3><p>持续健康管理：超越单个设备。</p>',
       '<h3>Sword Health 体系</h3><p>设备 + 临床团队 + 数据平台的持续健康服务。</p>')
rep(6, 'alt="Sword Move · 官方设备与 App"', 'alt="Sword Health 体系 · 官方设备与 App"')
rep(3, 'Sword Health / Move · 持续服务', 'Sword Health 体系 · 持续服务')
S[52] = S[52].replace('Sword Health / Move · 持续服务', 'Sword Health 体系 · 持续服务')
for n in (13, 14, 15):
    s = page(n).replace('Sword Health / Move', 'Sword Health 体系').replace('Sword Move 官方', 'Sword Health 体系官方')
    setpage(n, s)

# ---------------------------------------------------------------- 4. image swaps (no repeats, people-using scenes)
def duo(items):
    """items = [(src, caption), (src, caption)] — two large images side by side."""
    out = ['<div class="v112-duo">']
    for src, cap in items:
        out.append('<figure><img src="%s" alt="%s" loading="eager"/><figcaption>%s</figcaption></figure>'
                   % (src, cap.replace('"',''), cap))
    out.append('</div>')
    return ''.join(out)

# --- P5 intention images: remove duplicate v18_muse_close, use real people
rep(5, 'assets/optimized/v18_muse_close.jpg', 'assets/cases/muse2/v4-m2-gal-close-1362.webp')
rep(5, 'alt="心理与觉察 · 意向图"', 'alt="Muse 2 · 官方头带与佩戴特写"')
# --- P6 four brand cards: real product / people-using images, all different
rep(6, 'assets/optimized/v18_lingo_sensor.jpg', 'assets/optimized/lingo-hero.jpg')
rep(6, 'alt="Lingo · 官方贴片与传感器"', 'alt="Lingo · 真人使用官方场景"')
rep(6, 'assets/optimized/v18_muse_specs.jpg', 'assets/cases/muse2/v4-m2-gal-woman-1362.webp')
rep(6, 'alt="Muse 2 · 官方产品规格图"', 'alt="Muse 2 · 真人佩戴官方场景"')
rep(6, 'assets/optimized/v18_cb_headset.jpg', 'assets/optimized/chewbit-eating.jpg')
rep(6, 'alt="ChewBit · 官方装置示意图"', 'alt="ChewBit · 真人佩戴设备进食场景"')

# --- Lingo: patch ON ARM + real-time glucose UI, both large, side by side
rep(7, 'assets/optimized/lingo-hero.jpg', 'assets/cases/lingo/glucose_nav_card_41db9c6cc0.png')
rep(7, 'alt="Abbott 官方穿戴场景"', 'alt="Abbott Lingo 官方场景 · 贴片贴在手臂上"')
rep(7, '<figcaption>Abbott 官方穿戴场景', '<figcaption>Abbott Lingo 官方场景 · 贴片贴在手臂上')
swap_figure(8, 'assets/optimized/v18_lingo_sensor.jpg',
    duo([('assets/cases/lingo/Lingo_Experience_2_US_image_d_2775d36efe.png', '官方场景 · 手机实时读取贴片血糖'),
         ('assets/cases/lingo/See_real_time_data_31dfa30b76.png', 'Lingo App · 实时葡萄糖曲线与数值')]))
rep(9, 'assets/optimized/v18_lingo_sensor.jpg', 'assets/optimized/v18_lingo_habits.jpg')
rep(9, 'alt="Abbott 官方传感器与贴片 · 官方产品图"', 'alt="Lingo 官方场景 · 饮食事件与 App 曲线"')
rep(9, '<figcaption>Abbott 官方传感器与贴片 · 官方产品图</figcaption>',
       '<figcaption>Lingo 官方场景 · 饮食事件与 App 曲线</figcaption>')

# --- Muse: real people using it
rep(10, 'assets/optimized/v18_muse_close.jpg', 'assets/cases/muse2/v4-m2-gal-man-1362.webp')
rep(10, 'alt="Muse 2 官方佩戴场景"', 'alt="Muse 2 · 真人佩戴头带官方场景"')

# --- Sword Health: two big App UI screens instead of a text diagram
swap_figure(14, 'diagram_showing_sword_move_features_and_advantages_desktop_ea3863a34a.png',
    duo([('assets/cases/sword_move/sword_app_move_weekly_plan_77a4ed9fe3.png', 'Sword Health App · 每周训练计划界面'),
         ('assets/cases/sword_move/sword_app_move_pairing_tracker_47648397ef.png', 'Sword Health App · 治疗师配对与进度界面')]))

# --- Wearables: people actually using the products
rep(22, 'assets/optimized/v18_vp_eye.jpg', 'assets/cases/visionpro/VisionPro-hero.jpg')
rep(22, 'alt="HEAD · 眼动追踪 · 官方图"', 'alt="Apple Vision Pro · 真人佩戴官方场景"')

# --- Pokémon Sleep: many large official UI / UX screens
rep(39, 'assets/optimized/v18_ss_action.jpg', 'assets/cases/pokemon_sleep/PokemonSleep-appstore-03.png')
rep(39, 'alt="Nintendo Switch Sports 官方体感场景 · 官方图"', 'alt="Pokémon Sleep 官方界面 · 卡比兽与睡眠分数主界面"')
rep(39, '<figcaption>Nintendo Switch Sports 官方体感场景 · 官方图</figcaption>',
       '<figcaption>Pokémon Sleep 官方交互界面 · 卡比兽主界面</figcaption>')
rep(39, '<div class="source">ART × TECHNOLOGY / HEALTHCARE INTELLIGENCE</div>',
       '<div class="source"><a href="%s" target="_blank" rel="noopener">Pokémon Sleep 官方 ↗</a></div>' % POKE)
swap_figure(41, 'assets/cases/pokemon_sleep/PokemonSleep-keyvisual.webp',
    duo([('assets/cases/pokemon_sleep/PokemonSleep-appstore-01.png', '官方 UI 01 · 睡前开启睡眠追踪'),
         ('assets/cases/pokemon_sleep/PokemonSleep-appstore-02.png', '官方 UI 02 · 睡眠时长与睡眠分数报告')]))
swap_figure(42, 'assets/cases/pokemon_sleep/PokemonSleep-system-sleep.jpg',
    duo([('assets/cases/pokemon_sleep/PokemonSleep-appstore-04.png', '官方 UI 03 · Sleep Style Dex 睡姿图鉴'),
         ('assets/cases/pokemon_sleep/PokemonSleep-appstore-05.png', '官方 UI 04 · 喂树果养成卡比兽')]))
swap_figure(48, 'assets/optimized/v18_ss_dev.jpg',
    duo([('assets/cases/pokemon_sleep/PokemonSleep-appstore-07.png', '官方 UI 05 · 睡眠阶段数据详情'),
         ('assets/cases/pokemon_sleep/PokemonSleep-appstore-08.png', '官方 UI 06 · 每周睡眠节律与奖励')]))
rep(48, '<div class="source">ART × TECHNOLOGY / HEALTHCARE INTELLIGENCE</div>',
       '<div class="source"><a href="%s" target="_blank" rel="noopener">Pokémon Sleep 官方 ↗</a></div>' % POKE)

# ---------------------------------------------------------------- 5. clickable official links on every product image
PAGE_HREF = {
 5:[LINGO, MUSE, OURA, APPLE],
 6:[LINGO, MUSE, SWORDH, CHEW],
 7:LINGO, 8:LINGO, 9:LINGO,
 10:MUSE, 11:MUSE, 12:MUSE,
 13:SWORD, 14:SWORD, 15:SWORD,
 16:CHEW, 17:CHEW, 18:GER,
 22:APPLE, 23:APPLE, 24:APPLE,
 25:OURA, 26:OURA,
 39:POKE, 41:POKE, 42:POKE, 48:POKE,
 43:NIN, 44:NIN,
}
def add_hrefs(sec, url):
    if isinstance(url, (list, tuple)):
        it = iter(url)
        last = url[-1]
        def r(m):
            u = next(it, last)
            return '<figure data-href="%s" %s>' % (u, m.group(1))
        return re.sub(r'<figure\s+([^>]*?)>', r, sec)
    return sec.replace('<figure ', '<figure data-href="%s" ' % url)
for n, u in PAGE_HREF.items():
    setpage(n, add_hrefs(page(n), u))

# ---------------------------------------------------------------- 6. CSS + JS
CSS = r'''
<style id="v112-level-ui-duo">
/* ---- LEVEL / LV.x : gamified chapter numbering ---- */
.toc-hierarchy .toc-intro b::before,
.toc-hierarchy .toc-chapter header b::before{
  content:"LEVEL";display:block;font-size:9px;line-height:1.1;letter-spacing:.22em;
  font-weight:800;color:var(--fg-muted);margin-bottom:3px;opacity:.8;font-family:var(--p-font-body)
}
.toc-hierarchy .toc-intro b,.toc-hierarchy .toc-chapter header b{font-size:31px;white-space:nowrap}
.toc-hierarchy .toc-chapter header{gap:14px}
.toc-hierarchy .toc-chapter header h2{min-width:0;flex:1}
.slide[data-kind="CHAPTER"] .statement::before{
  content:"LEVEL";display:block;font-size:12px;line-height:1.1;letter-spacing:.26em;
  font-weight:800;color:var(--fg-muted);margin-bottom:12px;font-family:var(--p-font-body)
}
.slide[data-kind="CHAPTER"] .statement{font-size:58px}

/* ---- P2 : two large buttons in the top-right empty area ---- */
.slide[data-kind="INTRO"] .heading{display:flex;align-items:center;justify-content:space-between;gap:24px}
.slide[data-kind="INTRO"] .heading h1{margin:0;font-size:54px}
.v112-actions{display:flex;gap:12px;flex:none}
.v112-btn{
  display:flex;flex-direction:column;gap:4px;min-width:158px;padding:13px 20px;
  text-decoration:none;background:var(--surface);color:var(--fg);
  border:2px solid var(--accent-on-light);box-shadow:5px 5px 0 var(--p-paper-4);
  font-weight:800;font-size:20px;line-height:1.15;
  transition:transform .15s ease,box-shadow .15s ease
}
.v112-btn:hover{transform:translate(-2px,-2px);box-shadow:7px 7px 0 var(--p-paper-4)}
.v112-btn small{font-size:10px;letter-spacing:.16em;font-weight:700;color:var(--fg-muted)}
.v112-btn.primary{background:var(--p-acid);border-color:var(--p-acid-deep);color:var(--p-ink)}

/* ---- two large official images side by side (left/right, never stacked) ---- */
.v112-duo{
  display:grid;grid-template-columns:1fr 1fr;gap:12px;
  flex:1;min-height:0;height:100%;align-self:stretch
}
.v112-duo figure{
  margin:0;min-height:0;height:100%;display:flex;flex-direction:column;gap:6px;
  border:1px solid var(--hairline);background:#fff;padding:8px;overflow:hidden
}
.v112-duo img{
  flex:1;min-height:0;width:100%;height:100%;
  object-fit:contain;background:#fff;display:block
}
.v112-duo figcaption{
  flex:none;font-size:11px;line-height:1.3;letter-spacing:.03em;
  color:var(--fg-muted);text-align:center
}
.case-layout>.v112-duo,.wide-split>.v112-duo{height:100%;min-height:0}
.slide[data-title="Pokémon Sleep."] .split.case{align-items:stretch;min-height:0}
.slide[data-title="Pokémon Sleep."] .split.case>div:last-child{display:flex;min-height:0;height:100%}
.slide[data-title="Pokémon Sleep."] .split.case>div:first-child{min-height:0}

/* ---- every product image is a clickable official-site link ---- */
figure[data-href]{cursor:pointer;position:relative}
figure[data-href]::after{
  content:"↗ 官网";position:absolute;right:8px;top:8px;z-index:3;
  background:var(--p-ink);color:var(--p-white);
  font-size:10px;font-weight:800;letter-spacing:.08em;padding:4px 8px;
  pointer-events:none;opacity:.86;font-family:var(--p-font-body)
}
</style>
'''
JS = r'''
<script>
/* V1.12 — click any official product image to open its product / spec page */
document.querySelectorAll('figure[data-href]').forEach(function(el){
  el.addEventListener('click',function(ev){
    if(ev.target.closest && ev.target.closest('a')) return;
    window.open(el.getAttribute('data-href'),'_blank','noopener');
  });
});
</script>
'''
assert '</head>' in head
head = head.replace('</head>', CSS + '</head>', 1)
out = head + ''.join(S)
assert '</body>' in out
out = out.replace('</body>', JS + '</body>', 1)
open(OUT, 'w', encoding='utf-8').write(out)

# ---------------------------------------------------------------- sanity
import collections
n = out.count('<section class="slide')
imgs = re.findall(r'<img[^>]*?src="([^"]+)"', out)
print('slides:', n, ' imgs:', len(imgs), ' broken-ref check next')
dup = [(k,v) for k,v in collections.Counter(imgs).items() if v > 1]
print('duplicate imgs:', dup)
missing = [p for p in imgs if p.startswith('assets/') and not os.path.exists(p)]
print('missing files:', missing)
print('LV.0:', out.count('LV.0'), 'LV.1:', out.count('LV.1'), 'LV.999:', out.count('LV.999'))
print('duo blocks:', out.count('v112-duo'), ' clickable figures:', out.count('data-href='))
print('Sword Health 体系:', out.count('Sword Health 体系'))
print('CO-EVO:', out.count('CO-EVO'))
PY_MARK = None
