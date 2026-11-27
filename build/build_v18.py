# -*- coding: utf-8 -*-
"""v1.8: large official imagery everywhere.

User rules (accumulated):
  - every image BIG and CLEAR; no small 3-column strips
  - P6: four brand images, vertical fill, NO note bar
  - ch1 case pages: ONE image filling the entire right half (cover-fit)
  - text-only pages (P5/P22 cards, P39/P48) get images wherever space allows
  - deep analysis stays visible on the page (deep-read lines / full-width heroes)
"""
from pathlib import Path
from PIL import Image
import re

ROOT = Path(__file__).resolve().parent
SRC = ROOT / 'Health_by_Design_Lecture_v1_7.html'
DST = ROOT / 'Health_by_Design_Lecture_v1_8.html'
OPT = ROOT / 'assets/optimized'
OPT.mkdir(exist_ok=True)
s = SRC.read_text(encoding='utf-8')

C = {
    'lingo': 'assets/cases/lingo/',
    'muse': 'assets/cases/muse2/',
    'sword': 'assets/cases/sword_move/',
    'chewbit': 'assets/cases/chewbit/',
    'ger': 'assets/cases/ger_mood_sweater/',
    'ss': 'assets/cases/switch_sports/',
    'vp': 'assets/cases/visionpro/',
}
SRC_IMG = {
    'lingo_sensor':   C['lingo'] + 'sensor_loop_frame02_79bd5c9541.png',
    'lingo_progress': C['lingo'] + 'Progress_and_insights_043dc2a27d.png',
    'muse_specs':     C['muse']  + 'v4-m2-specs-fig-978.webp',
    'muse_close':     C['muse']  + 'v4-m2-gal-close-1362.webp',
    'muse_graph':     C['muse']  + 'v4-graph-mind-722.webp',
    'sword_pairing':  C['sword'] + 'sword_app_move_pairing_tracker_47648397ef.png',
    'sword_band':     C['sword'] + 'sword_move_band_with_sword_app_interface_showing_move_program_and_exercises_png_8a76e10892.png',
    'sword_path':     C['sword'] + 'diagram_detailing_therapy_path_between_move_and_thrive_desktop_no_BG_bab063bbc7.png',
    'cb_actuator':    C['chewbit'] + 'ChewBit-actuator.jpg',
    'cb_sliders':     C['chewbit'] + 'ChewBit-texture-sliders.jpg',
    'cb_vrfood':      C['chewbit'] + 'ChewBit-VR-food.jpg',
    'cb_headset':     C['chewbit'] + 'ChewBit-headset-illustration.jpg',
    'ger_katie':      C['ger'] + 'katiefullcropp.jpg',
    'ss_scene':       C['ss'] + 'SwitchSports-shot-282ce6a9.jpg',
    'ss_action':      C['ss'] + 'SwitchSports-shot-d008f831.jpg',
    'ss_dev':         C['ss'] + 'SwitchSports-article-developer.jpg',
    'vp_eye':         C['vp'] + 'VisionPro-eye-tracking.jpg',
    'vp_hand':        C['vp'] + 'VisionPro-hands.jpg',
    'propel':         'assets/papers/PropelWalker-project.jpg',
    'ww_poster':      'assets/posters/WeightedWalking-poster-v1.1.jpg',
    'oura_life':      'assets/optimized/oura-lifestyle.jpg',
}

def opt_img(key, width=1400):
    src, out = ROOT / SRC_IMG[key], OPT / ('v18_' + key + '.jpg')
    im = Image.open(src)
    if im.mode in ('RGBA', 'LA', 'P'):
        rgba = im.convert('RGBA')
        bg = Image.new('RGBA', rgba.size, (255, 255, 255, 255))
        bg.alpha_composite(rgba); im = bg.convert('RGB')
    else:
        im = im.convert('RGB')
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.Resampling.LANCZOS)
    im.save(out, 'JPEG', quality=88, optimize=True)
    return 'assets/optimized/' + out.name

IMG = {k: opt_img(k) for k in SRC_IMG}
print('optimized', len(IMG), 'official images')

# ---------------------------------------------------------------------------
# helper: inject one cover image at the top of each card article
# ---------------------------------------------------------------------------
def inject_card_imgs(html, items):
    arts = re.findall(r'<article>.*?</article>', html, re.S)
    if len(arts) != len(items):
        raise SystemExit('card count mismatch: %d vs %d' % (len(arts), len(items)))
    for art, (key, alt) in zip(arts, items):
        body = art[len('<article>'):-len('</article>')]
        fig = ('<figure class="mapimg"><img src="%s" alt="%s" loading="eager"/></figure>'
               % (IMG[key], alt))
        new = '<article>' + fig + '<div class="cardtext">' + body + '</div>' + '</article>'
        html = html.replace(art, new, 1)
    return html

# ---------------------------------------------------------------------------
# 1. P6 CASE MAP: four vertical brand images, note bar removed
# ---------------------------------------------------------------------------
m6 = re.search(r'(<section class="slide" data-kind="CASE MAP".*?</section>)', s, re.S)
p6 = m6.group(1)
p6 = inject_card_imgs(p6, [
    ('lingo_sensor', 'Lingo · 官方贴片与传感器'),
    ('muse_specs',   'Muse 2 · 官方产品规格图'),
    ('sword_band',   'Sword Move · 官方设备与 App'),
    ('cb_headset',   'ChewBit · 官方装置示意图'),
])
s = s[:m6.start()] + p6 + s[m6.end():]

# ---------------------------------------------------------------------------
# 2. P5 BACKGROUND: four mood images on the four scene cards
# ---------------------------------------------------------------------------
m5 = re.search(r'<section class="slide"[^>]*data-title="Healthcare 不止医院。".*?</section>', s, re.S)
if not m5:
    raise SystemExit('P5 not found')
p5 = m5.group(0)
p5 = inject_card_imgs(p5, [
    ('ss_scene',  '运动与身体 · 意向图'),
    ('muse_close','心理与觉察 · 意向图'),
    ('oura_life', '日常健康管理 · 意向图'),
    ('propel',    '照护与无障碍 · 意向图'),
])
s = s[:m5.start()] + p5 + s[m5.end():]

# ---------------------------------------------------------------------------
# 3. P22 BACKGROUND: images on HEAD / HAND / BODY cards
# ---------------------------------------------------------------------------
m22 = re.search(r'<section class="slide"[^>]*data-title="机器如何理解身体？".*?</section>', s, re.S)
if not m22:
    raise SystemExit('P22 not found')
p22 = m22.group(0)
p22 = inject_card_imgs(p22, [
    ('vp_eye',    'HEAD · 眼动追踪 · 官方图'),
    ('vp_hand',   'HAND · 手势输入 · 官方图'),
    ('cb_actuator','BODY · 力反馈执行器 · 官方图'),
])
s = s[:m22.start()] + p22 + s[m22.end():]

# ---------------------------------------------------------------------------
# 4. Chapter one cases: ONE cover image filling the whole right half
# ---------------------------------------------------------------------------
DIVES = {
    7:  '买单的不是分数，是第一次看见餐后 165–178 mg/dL 的 Aha 时刻：「饭后走一走，曲线就平了」。',
    8:  '评测共识：「很棒的两周实验，但不是值得长期订阅的习惯」——价值峰值在教育期，不在长期监控期。',
    10: '用户买的不是脑电数据，是「一个能让我坚持、能看见自己在进步的理由」。',
    11: '第一次练习 21% calm、新手平均 41%——排名激励既打击新手，也把觉察变成追分。',
    13: '用方买「能跳起来追着孩子跑」，买方买 3.3x ROI——同一产品，两层买单逻辑。',
    14: '为什么不是纯 App？「缺指导、不知道下一步」的解法是真人问责：DPT、平均 6 年经验、无限次沟通。',
    16: '下颌追踪 + 可调气动反馈重建食物质地；康复是探索，不是已验证疗效。',
    18: 'EDA 反映生理唤醒，不等于具体情绪；公开展示身体信号要考虑同意、控制与隐私。',
}
DIVE_ANCHOR = {
    7:  '</div><figure class="official">',
    8:  '</div><figure class="official">',
    10: '</div><figure class="official">',
    13: '</div><figure class="official">',
    18: '</div><figure class="photo poster">',
    11: '</div><div class="visualstack">',
    14: '</div><div class="visualstack">',
    16: '</div><div><figure class="photo poster">',
}
SRC_SWAP = {
    7:  ('assets/optimized/lingo-experience.jpg', 'assets/optimized/lingo-hero.jpg'),
    8:  ('assets/optimized/lingo-realtime.jpg',   IMG['lingo_sensor']),
    10: ('assets/cases/muse2/v4-m2-gal-woman-1362.webp', IMG['muse_close']),
}
# text-only analysis pages -> TEXT LEFT, ONE LARGE IMAGE RIGHT (never stacked)
WIDE_HERO = {
    9:  ('lingo_sensor', 'Abbott 官方传感器与贴片 · 官方产品图'),
    12: ('muse_graph',   'Muse 官方状态曲线与反馈界面 · 官方图'),
    15: ('sword_path',   'Sword 官方治疗路径服务图 · 官方图'),
    17: ('cb_sliders',   'ChewBit 官方质地参数滑块与实验设置 · 论文原图'),
    39: ('ss_action',    'Nintendo Switch Sports 官方体感场景 · 官方图'),
    48: ('ss_dev',       '体感运动开发与机制素材 · 官方图'),
}
# "cards on top / images below" deconstruction pages -> left/right too
STACK_TO_WIDE = (24, 26, 42, 44)

def wide_hero_html(src, cap):
    return ('<figure class="wide-hero"><img src="%s" alt="%s" loading="eager"/>'
            '<figcaption>%s</figcaption></figure>' % (src, cap, cap))

def to_wide_split(sec, hero):
    """wrap content children in a LEFT column and place ONE big hero on the RIGHT"""
    sec = sec.replace('<div class="content">',
                      '<div class="content"><div class="wide-split"><div class="wide-left">', 1)
    anchor = '</div></div><div class="footer">'
    idx = sec.rfind(anchor)
    if idx < 0:
        raise SystemExit('wide-split boundary not found')
    sec = (sec[:idx] + '</div></div>' + hero + '</div></div><div class="footer">'
           + sec[idx + len(anchor):])
    return sec

ALL = set(DIVES) | set(WIDE_HERO) | set(STACK_TO_WIDE)
secs = list(re.finditer(r'<section class="slide.*?</section>', s, re.S))
for page in sorted(ALL, reverse=True):
    mm = secs[page - 1]
    sec = mm.group(0)

    if page in DIVES:
        a = DIVE_ANCHOR[page]
        if sec.count(a) != 1:
            raise SystemExit('dive anchor not unique P%d' % page)
        dive = '<div class="deepdive"><b>深度解读 / DEEP READ</b><span>%s</span></div>' % DIVES[page]
        sec = sec.replace(a, dive + a, 1)

    if page in SRC_SWAP:
        old, new = SRC_SWAP[page]
        if old not in sec:
            raise SystemExit('src swap miss P%d: %s' % (page, old))
        sec = sec.replace(old, new, 1)

    # stacked two-figure pages become ONE full-bleed image
    if page in (11, 14):
        sec = re.sub(r'<figure class="official">.*?</figure>', '', sec, count=1, flags=re.S)

    if page in STACK_TO_WIDE:
        vm = re.search(r'<div class="visualstack"[^>]*>(.*?)</div>\s*<div class="takeaway">', sec, re.S)
        if not vm:
            raise SystemExit('visualstack not found P%d' % page)
        block = vm.group(0)
        imgtag = re.search(r'<img[^>]*>', vm.group(1)).group(0)
        src = re.search(r'src="([^"]+)"', imgtag).group(1)
        am = re.search(r'alt="([^"]*)"', imgtag)
        cap = (am.group(1) if am else '官方产品图') + ' · 官方图'
        cut = block.rfind('</div>') + len('</div>')
        sec = sec[:vm.start()] + block[cut:] + sec[vm.end():]
        sec = to_wide_split(sec, wide_hero_html(src, cap))

    if page in WIDE_HERO:
        key, cap = WIDE_HERO[page]
        sec = to_wide_split(sec, wide_hero_html(IMG[key], cap))

    s = s[:mm.start()] + sec + s[mm.end():]

# ---------------------------------------------------------------------------
# 5. CSS
# ---------------------------------------------------------------------------
css = '''
<style id="v18-large-official-images">
/* ===== P6 + P5: card images fill the card; P6 note removed ===== */
.slide[data-kind="CASE MAP"] .takeaway{display:none}
.slide[data-kind="CASE MAP"] .content,
.slide[data-title="Healthcare 不止医院。"] .content{gap:14px}
.slide[data-kind="CASE MAP"] .cards.four,
.slide[data-title="Healthcare 不止医院。"] .cards.four{gap:16px;flex:1;min-height:0}
.slide[data-kind="CASE MAP"] .cards.four article,
.slide[data-title="Healthcare 不止医院。"] .cards.four article{
  display:flex;flex-direction:column;gap:8px;min-height:0;padding:0;
  border-top:0;border-left:3px solid var(--accent-on-light);overflow:hidden;
  background:var(--surface);
}
.mapimg{margin:0;flex:1;min-height:0;width:100%}
.mapimg img{width:100%;height:100%;object-fit:cover;display:block}
.mapimg.mood img{object-fit:cover}
/* text block inside the card */
.slide[data-kind="CASE MAP"] .cards.four article .cardtext,
.slide[data-title="Healthcare 不止医院。"] .cards.four article .cardtext{
  padding:12px 14px 14px;display:flex;flex-direction:column;gap:5px;
}
.slide[data-kind="CASE MAP"] .cards.four article h3,
.slide[data-title="Healthcare 不止医院。"] .cards.four article h3{font-size:24px;margin:0;line-height:1.1}
.slide[data-kind="CASE MAP"] .cards.four article p,
.slide[data-title="Healthcare 不止医院。"] .cards.four article p{font-size:13.5px;line-height:1.35;margin:0}
.slide[data-kind="CASE MAP"] .cards.four article .eyebrow,
.slide[data-title="Healthcare 不止医院。"] .cards.four article .eyebrow{font-size:10px}
/* P22: three cards keep a fixed-height image */
.slide[data-title="机器如何理解身体？"] .cards.three{gap:12px;align-items:stretch}
.slide[data-title="机器如何理解身体？"] .cards.three article{
  display:flex;flex-direction:column;gap:6px;min-height:0;padding:0;overflow:hidden;
}
.slide[data-title="机器如何理解身体？"] .mapimg{flex:none;height:158px}
.slide[data-title="机器如何理解身体？"] .cards.three article .cardtext{padding:10px 12px 12px}

/* ===== chapter-one cases: single image fills the whole right half ===== */
.slide[data-case] .content{gap:10px}
.slide[data-case] .case-layout{
  flex:1;min-height:0;align-items:stretch;
  grid-template-columns:.72fr 1.28fr;gap:22px;
}
.slide[data-case] .case-text{justify-content:flex-start;gap:9px;min-height:0}
.slide[data-case] .case-text .detail{padding:11px 16px}
.slide[data-case] .case-text .detail h3{font-size:20px;line-height:1.2}
.slide[data-case] .case-text .detail p{font-size:15.5px;line-height:1.4;margin:5px 0 0}
/* the right figure = full height, edge to edge */
.slide[data-case] .case-layout figure,
.slide[data-case] .visualstack figure.official{
  display:flex;flex-direction:column;height:100%;min-height:0;margin:0;
}
.slide[data-case] .case-layout .imageframe,
.slide[data-case] .visualstack .imageframe{flex:1;min-height:0;height:auto}
.slide[data-case] .case-layout .imageframe img,
.slide[data-case] .visualstack .imageframe img{width:100%;height:100%;object-fit:cover}
/* ChewBit poster must stay complete: contain, not cover */
.slide[data-case="chewbit"] .case-layout .imageframe img,
.slide[data-case="chewbit"] .split.case .photo.poster img{object-fit:contain;background:#fff}
/* Muse portrait: keep the face in frame */
.slide[data-title="Muse 2 — 用感官反馈辅助自我调节"] .imageframe img{object-position:50% 28%}
/* single-figure stacks (chapter one) fill their column */
.visualstack{display:grid;grid-template-columns:1fr;gap:10px;min-height:0;height:100%}
.visualstack:has(figure:nth-child(2)){grid-template-columns:1fr 1fr}
.visualstack figure.official{display:flex;flex-direction:column;gap:6px;height:100%;min-height:0;margin:0;overflow:hidden}
.visualstack .imageframe{flex:1;min-height:0;height:auto}
.visualstack .imageframe img{width:100%;height:100%;object-fit:cover}
.visualstack figcaption{display:none}
/* captions removed on the full-bleed case images (sources live in the footer) */
.slide[data-case] .case-layout figcaption,
.slide[data-case] .visualstack figcaption{display:none}
.slide[data-case="chewbit"] figure.photo.poster figcaption{display:block}
/* poster figure (P16 / P18) fills the column */
.slide[data-case] .split.case{flex:1;min-height:0;align-items:stretch;gap:26px}
.slide[data-case] .split.case>div{min-height:0;display:flex;flex-direction:column;gap:10px}
.slide[data-case] .split.case figure.photo.poster,
.slide[data-case] .case-layout figure.photo.poster{
  display:flex;flex-direction:column;height:100%;min-height:0;margin:0;
}
.slide[data-case] .split.case .photo.poster img,
.slide[data-case] .case-layout figure.photo.poster img{
  flex:1;min-height:0;height:auto;width:100%;object-fit:cover;
}
.slide[data-case="chewbit"] .split.case .question{font-size:29px;line-height:1.25;margin:10px 0}
.slide[data-case="chewbit"] .split.case .lead{font-size:19px;line-height:1.42}
.slide[data-case="chewbit"] .split.case .small{font-size:12px}

/* ===== analysis pages: TEXT LEFT, ONE LARGE IMAGE RIGHT ===== */
.wide-split{flex:1;min-height:0;display:grid;grid-template-columns:.84fr 1.16fr;gap:20px;align-items:stretch}
.wide-left{display:flex;flex-direction:column;gap:9px;min-height:0;justify-content:flex-start}
.wide-left .case-evidence,.wide-left .cards.three{display:grid;grid-template-columns:1fr;gap:8px}
.wide-left .detail,.wide-left .cards.three article{min-height:0;padding:10px 14px}
.wide-left .detail h3,.wide-left .cards.three h3{font-size:18px;line-height:1.2}
.wide-left .detail p,.wide-left .cards.three p{font-size:14px;line-height:1.35;margin:3px 0 0}
.wide-left .takeaway{margin-top:auto;padding:9px 14px}
.wide-left .takeaway span{font-size:16px;line-height:1.36}
.wide-left .chain{margin-top:2px !important}
.wide-left .chain>div{padding:8px 9px}
.wide-left .chain small{font-size:12px}
.wide-left .chain strong{font-size:15px}
.wide-hero{
  margin:0;display:flex;flex-direction:column;gap:4px;min-height:0;height:100%;
  border:1px solid var(--hairline);background:var(--surface);padding:6px;
}
.wide-hero img{flex:1;min-height:0;width:100%;height:100%;object-fit:cover}
.wide-hero figcaption{font-size:10px;color:var(--fg-muted);text-align:right}
/* P39 has six small cards: two columns inside the left rail */
.slide[data-title="从游戏经验提取机制。"] .wide-left .cards.three{grid-template-columns:1fr 1fr}
.slide[data-case] .case-evidence{gap:11px}
.slide[data-case] .case-evidence .detail{min-height:0;padding:11px 16px}
.slide[data-case] .case-evidence .detail h3{font-size:19px}
.slide[data-case] .case-evidence .detail p{font-size:15.5px;line-height:1.4;margin:5px 0 0}
.slide[data-case] .takeaway{padding:9px 15px;gap:10px}
.slide[data-case] .takeaway span{font-size:17px;line-height:1.38}
.slide[data-case] .chain{margin-top:6px !important}
.slide[data-case] .chain>div{padding:9px 13px}
.slide[data-case] .chain small{font-size:15px}

/* deep-read line at the bottom of the left text column */
.deepdive{
  display:flex;flex-direction:column;gap:4px;margin-top:auto;
  border-left:4px solid var(--case, var(--accent-on-light));
  background:linear-gradient(95deg,var(--case-soft, var(--surface)),var(--surface) 78%);
  padding:9px 13px;
}
.deepdive b{font-size:10px;letter-spacing:.13em;color:var(--case, var(--accent-on-light))}
.deepdive span{font-size:14px;line-height:1.4;color:var(--fg)}

/* ===== later pages: images as large as the layout allows ===== */
.slide:not([data-case]) .imageframe{height:540px}
.slide:not([data-case]) .photo.poster img{height:540px}
.slide:not([data-case]) .split.case .photo img{height:540px}
.slide:not([data-case]) .iot-wrap .photo img{height:220px}
</style>
'''
s = s.replace('</head>', css + '</head>', 1)
DST.write_text(s, encoding='utf-8')
print('wrote', DST.name, len(s), 'chars')
