# -*- coding: utf-8 -*-
"""Build v1.5 from v1.4: layout fixes, QR workspaces, big contact QR cards, cover title, ChewBit poster."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / 'Health_by_Design_Lecture_v1_4.html'
DST = ROOT / 'Health_by_Design_Lecture_v1_5.html'
s = SRC.read_text(encoding='utf-8')


def must_replace(old, new, label):
    global s
    if old not in s:
        raise SystemExit('MISSING: ' + label)
    s = s.replace(old, new, 1)


# 1) Cover: full lecture title as the big type
s = s.replace('<title>HEALTH BY DESIGN · Lecture V1.4</title>',
              '<title>Gamify Design Strategy in Healthcare Intelligence System · V1.5</title>', 1)
must_replace('data-title="Design for a better body."',
             'data-title="Gamify Design Strategy in Healthcare Intelligence System"', 'cover data-title')
must_replace('<h1>Design for a better body.</h1>',
             '<h1>Gamify Design Strategy in Healthcare Intelligence System</h1>', 'cover h1')
must_replace('<div class="cover-type">HEALTH<br/><span>BY DESIGN.</span></div>',
             '<div class="cover-type">Gamify Design<br/><span>Strategy in</span><br/>Healthcare<br/>Intelligence System</div>',
             'cover type')
must_replace('<p>Gamify Design Strategy in Healthcare Intelligence System<br/><strong>智能健康系统中的游戏化设计策略</strong></p>',
             '<p><strong>智能健康系统中的游戏化设计策略</strong></p>', 'cover bottom text')

# 2) ChewBit: use the official SIGGRAPH Asia poster artwork and make it clickable to the original PDF
must_replace(
    '<figure class="photo poster"><img alt="ChewBit 论文原图：用户佩戴装置进食场景" loading="lazy" src="assets/optimized/chewbit-eating.jpg"/><figcaption>ChewBit 论文原图 · 用户进食场景</figcaption></figure>',
    '<figure class="photo poster"><a href="https://neoluxqq.github.io/assets/pdf/ChewBit-20251215.pdf" target="_blank" rel="noopener"><img alt="ChewBit 官方海报：面部气动触觉接口与 VR 进食场景" loading="lazy" src="assets/papers/ChewBit-preview.webp"/></a><figcaption>ChewBit 官方海报 · SIGGRAPH Asia 2025 · 点击查看论文 PDF ↗</figcaption></figure>',
    'chewbit poster')

# 3) Hands-on slides: add a large scannable QR strip for the live board
sensor_actions = '<div class="actions"><button data-copy="sensor">复制三组记录</button><button data-clear="sensor">清空记录</button><span>现场记录 / 也可使用纸质便利贴</span></div>'
sensor_qr = '''<div class="qr-strip">
<img src="assets/qr/board-sensor.png" alt="扫码进入身体信号共创便利贴网页"/>
<div><div class="eyebrow accent">SCAN · 微信扫码</div><h3>手机端实时便利贴</h3><p>扫码进入网页 → 选择 HEAD / HAND / BODY → 贴关键词；投屏每 3 秒自动刷新。</p><p class="small">health-sticky-wall.app.workbuddy.host/?board=sensor</p></div>
</div>'''
must_replace(sensor_actions, sensor_actions + sensor_qr, 'sensor qr strip')

game_actions = '<div class="actions"><button data-copy="game">复制记录</button><button data-clear="game">清空记录</button><span>教师现场合并相似机制</span></div>'
game_qr = '''<div class="qr-strip">
<img src="assets/qr/board-game.png" alt="扫码进入游戏机制共创便利贴网页"/>
<div><div class="eyebrow accent">SCAN · 微信扫码</div><h3>手机端实时便利贴</h3><p>扫码进入网页 → 选择 WHAT / WHY / WHERE ELSE → 贴机制关键词；投屏每 3 秒自动刷新。</p><p class="small">health-sticky-wall.app.workbuddy.host/?board=game</p></div>
</div>'''
must_replace(game_actions, game_actions + game_qr, 'game qr strip')

# 4) Closing slide: replace the three small images with three large scannable QR cards
i = s.index('<div class="contactgrid">')
j = s.index('<p class="small">', i)
closing_grid = '''<div class="contactgrid qrhero">
<article><img alt="个人网站二维码" src="assets/qr/portfolio.png"/><div><div class="eyebrow">PORTFOLIO / 扫码阅读</div><h3>个人网站</h3><p><a href="https://leonardolee351-lmx.github.io/Leonardo_Portfolio_2026/index.html" target="_blank" rel="noopener">leonardolee351-lmx.github.io ↗</a></p></div></article>
<article><img alt="小红书二维码" src="assets/qr/xiaohongshu-qr.png"/><div><div class="eyebrow">XIAOHONGSHU / 扫码关注</div><h3>小红书 · Leonardo Li</h3><p>小红书号 310709340</p></div></article>
<article><img alt="个人微信二维码" src="assets/qr/wechat-qr.png"/><div><div class="eyebrow">WECHAT / 扫码添加</div><h3>个人微信 · Leonardo Li</h3><p>中国香港 九龙城区</p></div></article>
</div>
'''
s = s[:i] + closing_grid + s[j:]

# 5) Overlay CSS: strict in-bounds layout fixes, no DOM flow changes beyond the new blocks
css = '''
<style id="v15-layout-fixes">
/* ---------- 1. Cover: long title, still inside the stage ---------- */
.slide[data-kind="OPENING"] .cover-type{font-size:76px;line-height:1.02;letter-spacing:-.035em}
.slide[data-kind="OPENING"] .cover-type span{white-space:nowrap}
.slide[data-kind="OPENING"] .cover-bottom p{font-size:22px}

/* ---------- 2. Case deconstruction pages 24 / 26: compact, no overlap ---------- */
.slide[data-title="From gesture to action."] .content,
.slide[data-title="From signal to meaning."] .content{gap:14px}
.slide[data-title="From gesture to action."] .case-evidence .detail,
.slide[data-title="From signal to meaning."] .case-evidence .detail{min-height:158px;padding:14px 17px}
.slide[data-title="From gesture to action."] .case-evidence .detail h3,
.slide[data-title="From signal to meaning."] .case-evidence .detail h3{font-size:23px;line-height:1.25}
.slide[data-title="From gesture to action."] .case-evidence .detail p,
.slide[data-title="From signal to meaning."] .case-evidence .detail p{font-size:18px;line-height:1.4;margin:8px 0 0}
.slide[data-title="From gesture to action."] .visualstack,
.slide[data-title="From signal to meaning."] .visualstack{gap:14px;margin-top:2px !important}
.slide[data-title="From gesture to action."] .visualstack .imageframe,
.slide[data-title="From signal to meaning."] .visualstack .imageframe{height:246px;min-height:0}
.slide[data-title="From gesture to action."] .official figcaption,
.slide[data-title="From signal to meaning."] .official figcaption{font-size:12px;padding-top:5px;margin-top:0;line-height:1.3}
.slide[data-title="From gesture to action."] .takeaway,
.slide[data-title="From signal to meaning."] .takeaway{padding:10px 16px;gap:14px}
.slide[data-title="From gesture to action."] .takeaway span,
.slide[data-title="From signal to meaning."] .takeaway span{font-size:19px;line-height:1.35}

/* ---------- 3. IoT page 30: tighten chain + diagram + takeaway ---------- */
.slide[data-title="Sensor → Processor → Actuator"] .content{gap:14px}
.slide[data-title="Sensor → Processor → Actuator"] .chain{gap:16px}
.slide[data-title="Sensor → Processor → Actuator"] .chain>div{padding:13px 16px;gap:6px}
.slide[data-title="Sensor → Processor → Actuator"] .chain strong{font-size:25px}
.slide[data-title="Sensor → Processor → Actuator"] .chain small{font-size:17px;line-height:1.3}
.slide[data-title="Sensor → Processor → Actuator"] .chain>div:not(:last-child):after{right:-18px;font-size:21px}
.slide[data-title="Sensor → Processor → Actuator"] .iot-wrap{margin-top:4px !important;padding:8px 12px}
.slide[data-title="Sensor → Processor → Actuator"] .iot-wrap .photo img{height:152px}
.slide[data-title="Sensor → Processor → Actuator"] .iot-wrap figcaption{font-size:12px;padding-top:5px}
.slide[data-title="Sensor → Processor → Actuator"] .takeaway{padding:10px 16px}
.slide[data-title="Sensor → Processor → Actuator"] .takeaway span{font-size:18px;line-height:1.35}

/* ---------- 4. Hands-on QR strips ---------- */
.slide[data-title="三组共创白板。"] .content,
.slide[data-title="把游戏机制贴上来。"] .content{gap:14px}
.slide[data-title="三组共创白板。"] .workgrid textarea,
.slide[data-title="把游戏机制贴上来。"] .workgrid textarea{height:136px;min-height:0}
.qr-strip{display:flex;align-items:center;gap:18px;background:var(--surface);border:1px solid var(--hairline);border-left:5px solid var(--accent-on-light);padding:10px 16px;min-width:0}
.qr-strip img{width:108px;height:108px;flex:none;object-fit:contain;background:#fff;padding:5px;border:1px solid var(--hairline)}
.qr-strip>div{min-width:0}
.qr-strip .eyebrow{font-size:11px}
.qr-strip h3{font-size:22px;margin:3px 0 5px}
.qr-strip p{font-size:15px;line-height:1.4;margin:0;overflow-wrap:anywhere}
.qr-strip .small{font-size:12px;color:var(--fg-muted);margin-top:4px}

/* ---------- 5. Closing: three large, scannable QR cards ---------- */
.slide[data-kind="CLOSING"] .contacthero{font-size:74px}
.slide[data-kind="CLOSING"] .cover-main{gap:12px}
/* QR page must be immediately readable for scanning: no entrance fade */
.slide[data-kind="CLOSING"] .cover-main>*{animation:none !important;opacity:1 !important;transform:none !important}
.contactgrid.qrhero{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin:12px 0}
.contactgrid.qrhero article{display:flex;flex-direction:column;align-items:center;gap:8px;padding:14px 12px;background:#2e3b30;text-align:center;min-width:0}
.contactgrid.qrhero img{width:min(100%,272px);height:272px;object-fit:contain;background:#fff;padding:8px;border:1px solid #d3d8c8}
.contactgrid.qrhero h3{font-size:21px;margin:2px 0}
.contactgrid.qrhero p{font-size:14px;margin:0;color:#d4e0cf;overflow-wrap:anywhere}
.contactgrid.qrhero .eyebrow{font-size:10px;color:var(--p-acid)}
.slide[data-kind="CLOSING"] .small{font-size:14px}
.slide[data-kind="CLOSING"] .contactgrid.qrhero a{color:var(--p-acid)}
</style>
'''
if '</head>' not in s:
    raise SystemExit('MISSING head')
s = s.replace('</head>', css + '</head>', 1)

DST.write_text(s, encoding='utf-8')
print('wrote', DST.name, len(s), 'chars')
