# -*- coding: utf-8 -*-
"""Build Health_by_Design_Lecture_v1_2.html from v1.1 shell + new 53-page content."""
import re, html as _html
from pathlib import Path

ROOT = Path(r'C:/Users/Administrator/WorkBuddy/2026-11-27-11-58-54')
V11 = Path(r'F:/Health_by_Design_Lecture_v1_1.html')

v11 = V11.read_text(encoding='utf-8')
head_end = v11.index('<main id="stage">') + len('<main id="stage">')
HEAD = v11[:head_end]
TAIL = v11[v11.index('</main>'):]

# avatar base64 from v1.1 slide 02
m = re.search(r'data:image/[^;]+;base64,[A-Za-z0-9+/=]+', v11[v11.index('data-kind="INTRO"'):v11.index('data-kind="INTRO"')+60000])
AVATAR = m.group(0) if m else ''

def esc(s):
    return _html.escape(s, quote=True)

def detail(eyebrow, h3, body):
    return (f'<article class="detail"><div class="eyebrow">{eyebrow}</div>'
            f'<h3>{h3}</h3><p>{body}</p></article>')

def cards(items, n='three'):
    inner = ''.join(f'<article><div class="eyebrow">{e}</div><h3>{h}</h3><p>{p}</p></article>' for e,h,p in items)
    return f'<div class="cards {n}">{inner}</div>'

def takeaway(label, text):
    return f'<div class="takeaway"><b>{label}</b><span>{text}</span></div>'

def official(src, alt, caption, link=None, fallback=None, frame='imageframe'):
    fb = f' data-fallback="{esc(fallback)}"' if fallback else ''
    missing = ''
    if link:
        missing = (f'<div class="imgmissing">官方原图未加载<br/>'
                   f'<a href="{esc(link)}" rel="noopener" target="_blank">打开原图 ↗</a></div>')
    return (f'<figure class="official"><div class="{frame}"><img alt="{esc(alt)}" loading="lazy" '
            f'src="{esc(src)}"{fb}/>{missing}</div>'
            f'<figcaption>{caption}</figcaption></figure>')

def photo(src, alt, caption, poster=False):
    cls = 'photo poster' if poster else 'photo'
    return f'<figure class="{cls}"><img alt="{esc(alt)}" loading="lazy" src="{esc(src)}"/><figcaption>{caption}</figcaption></figure>'

def case_layout(text_html, figure_html):
    return f'<div class="case-layout"><div class="case-text">{text_html}</div>{figure_html}</div>'

def case_evidence(items):
    return '<div class="case-evidence">' + ''.join(detail(*i) for i in items) + '</div>'

def split(left, right, case=False):
    return f'<div class="split{" case" if case else ""}"><div>{left}</div><div>{right}</div></div>'

def source_links(*items):
    parts = []
    for it in items:
        if isinstance(it, tuple):
            label, url = it
            parts.append(f'<a href="{esc(url)}" rel="noopener" target="_blank">{label} ↗</a>')
        else:
            parts.append(it)
    return ' · '.join(parts)

A = 'assets/'
O = A + 'optimized/'
C = A + 'cases/'

PAGES = []

def S(num, kind, level, title, body, note='', subtitle='', src='ART × TECHNOLOGY / HEALTHCARE INTELLIGENCE', dark=False):
    cls = 'slide dark' if dark else 'slide'
    sub = f'<p class="subtitle">{subtitle}</p>' if subtitle else ''
    PAGES.append(
        f'<section class="{cls}" data-kind="{esc(kind)}" data-level="{level}" '
        f'data-note="{esc(note)}" data-title="{esc(title)}">'
        f'<div class="top"><div class="brand"><i class="mark"></i> HEALTH BY DESIGN / LEVEL {level}</div>'
        f'<div class="kind">{esc(kind)}</div></div>'
        f'<div class="heading"><h1>{title}</h1>{sub}</div>'
        f'<div class="content">{body}</div>'
        f'<div class="footer"><div class="source">{src}</div><div class="num">{num:02d} / 53</div></div>'
        f'</section>'
    )

# ============================================================ PAGES
# ---------- PROLOGUE P01-P03 ----------
S(1,'OPENING','00','Design for a better body.',
  '<div class="cover-main"><div class="eyebrow">ART × TECHNOLOGY / GUEST LECTURE</div>'
  '<div class="cover-type">HEALTH<br/><span>BY DESIGN.</span></div>'
  '<div class="cover-bottom"><p>Gamify Design Strategy in Healthcare Intelligence System<br/><strong>智能健康系统中的游戏化设计策略</strong></p>'
  '<div class="track-mark">01 / 02 / 03<br/>→ CREATE</div></div></div>',
  note='一句话开场：今天不讲如何做医疗设备，而讲如何从真实健康场景发现设计机会，并把机制迁移到自己的能力范围内。',
  dark=True)

S(2,'INTRO','00','黎铭晞 / Leonardo Li',
  split(
    '<div class="eyebrow accent">HUMAN–COMPUTER INTERACTION</div>'
    '<h2 class="question">跨越数字与物理世界，<br/>让想法变得可触摸。</h2>'
    '<p class="lead">曾从事数字媒体艺术与城市设计；现在关注 Agent 的机制（Alignment / Memory / Trust）、具身性体验（Digital &amp; Tangible）与快速原型。近期 base 深圳与香港。</p>'
    '<p class="lead">个人锚点：小猫 · Citywalk · Archery · Vibe Coding。</p>'
    '<p class="small">About 与作品集以讲者官网为准；不擅自增加身份与成就。</p>',
    f'<figure class="photo"><img alt="讲者肖像" src="{AVATAR}"/><figcaption>Leonardo Li · 讲者</figcaption></figure>', case=True),
  note='对照 About 页面核对：leonardolee351-lmx.github.io/Leonardo_Portfolio_2026/about.html。个人网站 URL 已由讲者 2026-11-27 再次确认。',
  src=source_links(('个人网站 ↗','https://leonardolee351-lmx.github.io/Leonardo_Portfolio_2026/index.html'),('About ↗','https://leonardolee351-lmx.github.io/Leonardo_Portfolio_2026/about.html')))

S(3,'目录','00','目录',
  '<div class="toc">'
  '<div><b>01</b><h2>挖掘身边的健康场景</h2><p>案例鉴赏与设计洞察</p></div>'
  '<div><b>02</b><h2>可穿戴设备中的人机交互</h2><p>传感器、执行器与人机数据关系</p></div>'
  '<div><b>03</b><h2>可迁移的游戏化机制</h2><p>从游戏经验到产品与服务设计</p></div>'
  '<div><b>999</b><h2>你被强化了，快上！</h2><p>知识库储备、开题与资源分享</p></div></div>',
  note='目录用中文原稿标题，英文不替换中文原题。')

# ---------- LEVEL 01 P04-P20 ----------
S(4,'CHAPTER','01','挖掘身边的健康场景',
  '<div class="split"><div><div class="eyebrow accent">LEVEL 01 / DISCOVER</div>'
  '<h2 class="question">Healthcare<br/>不止医院。</h2>'
  '<p class="lead">从「医院＝健康」的刻板印象跳出来。健康设计机会来自具体的人与真实生活。</p></div>'
  '<div><div class="statement">01</div><p class="lead">Design Taste &amp; Product Sense<br/><br/>本章不设置 Hands-on，先训练眼睛：看懂一个作品好在哪里、为什么这样设计、策略能否迁移。</p></div></div>')

S(5,'BACKGROUND','01','Healthcare 不止医院。',
  cards([('01 / PHYSICAL','身体与运动','肌肉训练、康复、姿态、身体能力'),
         ('02 / MENTAL','心理与觉察','情绪、睡眠、压力、专注'),
         ('03 / EVERYDAY','日常健康','饮食、活动、习惯、长期管理'),
         ('04 / ACCESS','照护与无障碍','适老化、残障、患者、医护与设计师')], 'four') +
  takeaway('DESIGN TAKEAWAY','同一健康场景，可以是硬件、软件、服务、体验研究或专业工具。'),
  subtitle='健康设计机会来自具体的人与真实的生活。')

S(6,'CASE MAP','01','四种设计价值。',
  '<div class="cards four">'
  '<article><div class="eyebrow">SENSING / 揭示</div><h3>Lingo</h3><p>理解身体：揭示原本难以感知的信息。</p></article>'
  '<article><div class="eyebrow">REGULATING / 调节</div><h3>Muse 2</h3><p>辅助自我调节：把数据变成体验。</p></article>'
  '<article><div class="eyebrow">MANAGING / 管理</div><h3>Sword / Move</h3><p>持续健康管理：超越单个设备。</p></article>'
  '<article><div class="eyebrow">SIMULATING / 重构</div><h3>ChewBit</h3><p>重构身体体验：创造新的感官反馈。</p></article></div>'
  + takeaway('NOTE','这是教学分类，不是临床分类，也不互斥；一个案例可同时具备多种价值，这里按「主要设计价值」归类。先工业界，后学术界。'),
  subtitle='案例不是越多越好，而是兼具设计品味、真实需求、产品感、可认知性与可迁移性。')

# P07 Lingo - USER / CONTEXT / PAIN (deep)
S(7,'CASE STUDY','01','Lingo — 重新认识自己的身体',
  case_layout(
    detail('01 / USER','用户','18 岁及以上、不使用胰岛素、希望理解葡萄糖变化的成年人。') +
    detail('02 / CONTEXT','场景','餐后、运动前后、日常作息：想知道自己的身体对不同生活事件如何反应。') +
    detail('03 / PAIN POINT · 真实声音','核心痛点：体检正常却依然疲惫',
      'A1C 5.2、空腹 88mg/dL 看似健康，餐后却冲到 165–178mg/dL；下午 2–4 点掉到 68–74mg/dL。'
      '一位 41 岁女性、BMI 23.8 的「健康人」，6 个月自费 746 美元轮换 CGM——动机不是治病，而是「在代谢出问题前先搞懂自己」。'),
    official(O+'lingo-experience.jpg','Abbott 官方穿戴场景',
      'Abbott 官方穿戴场景 · <a href="https://www.hellolingo.com/" target="_blank" rel="noopener">原始出处 ↗</a>',
      link='https://www.hellolingo.com/')),
  note='痛点深挖：用户买的是「把看不见的身体变得可解释」的 Aha 时刻，不是一个分数。第一个月她就发现抽血永远查不出的事：餐后破 160、睡不足 6 小时次日平均血糖高 11mg/dL 且餐后峰值高 22、午后塌陷对应多年疲劳。评论高频买单瞬间：「半夜吃冰淇淋的峰值比想象中陡」「饭后走一走曲线就平了」。',
  subtitle='01 / SENSING · 工业界 / 问题定义',
  src=source_links(('Lingo 官网 ↗','https://www.hellolingo.com/'),('FDA 510(k) K233655 ↗','https://www.accessdata.fda.gov/cdrh_docs/pdf23/K233655.pdf')))

# P08 Lingo - SOLUTION + APPRECIATION
S(8,'CASE DECONSTRUCTION','01','Lingo — 解决方案与设计品鉴',
  case_layout(
    detail('04 / SOLUTION','Solution','上臂贴片 + 手机 App：持续读数，记录饮食与活动，提供趋势与个性化提示。') +
    detail('FORM & ERGONOMICS','品鉴：造型与人因','低存在感的白色圆形贴片与无屏硬件，把主要信息交给 App；生活化摄影而非病房式视觉语言——长期佩戴要降低存在感与社交暴露。') +
    detail('INTERACTION & PRODUCT SENSE','品鉴：交互与产品细节','曲线与事件记录放在同一时间轴；Lingo Count 把变化转化为便于理解的指标。强调「观察」而非把分数当健康本身。'),
    official(O+'lingo-realtime.jpg','Abbott 官方 App 实时数据与趋势界面',
      'Abbott 官方 App 界面 · <a href="https://www.hellolingo.com/" target="_blank" rel="noopener">原始出处 ↗</a>',
      link='https://www.hellolingo.com/')),
  note='付费意愿的真相：定价约 $49–89/月，大量用户做 1–3 个月短期自我实验后停用——评测共识是「很棒的两周实验，但不是值得长期订阅的习惯」。设计机会在产品价值「教育期」而非「长期监控期」。',
  subtitle='01 / SENSING · 为什么做成这样？',
  src=source_links(('Lingo 官网 ↗','https://www.hellolingo.com/'),('FDA 510(k) K233655 ↗','https://www.accessdata.fda.gov/cdrh_docs/pdf23/K233655.pdf')))

# P09 Lingo - SENSOR / VALIDATION / INSIGHT / BUY
S(9,'CASE INSIGHT','01','Lingo — 从机制到洞察',
  case_evidence([
    ('05 / SENSOR × BEHAVIOR','相关传感器与行为',
     '皮下微小感应丝测量组织间液葡萄糖，每分钟向手机提供数据，最长 14 天——不是无创光学测量。饮食/运动主要来自用户记录或连接应用。'),
    ('06 / RESULT & VALIDATION','结果与验证',
     'FDA 510(k) K233655（2024）：验证技术性能与适用范围，不能据此断言健康人长期改变行为或改善临床结局。'),
    ('07 / DESIGN INSIGHT','设计洞察',
     '让用户看见原本难以感知的身体变化，并把数据放回生活情境。<br/><br/><b>迁移：</b>用模拟时间序列 + 事件标注做交互原型；不做侵入式传感器。')]) +
  takeaway('用户为谁买单',
    '真实抱怨即真实痛点：约 15% 传感器提前失效、读数常比指尖血低 20–40mg/dL、无低血糖警报、订阅贵、对数字强迫性追踪——把这些当作「设计要解决的真实阻力」讲。'),
  note='事实边界：组织间液葡萄糖 ≠ 直接血糖；不得称无创；用户自述是个体经验不是临床证据。用户据此把早餐从燕麦改成鸡蛋蔬菜（峰值 152→118）、晚餐后走 15 分钟（峰值降 24）、晚餐提前到 7 点（夜间均值 91→82）——这是「设计改变行为」的具体证据，但属个体自述。',
  subtitle='01 / SENSING · 区分事实、证据与设计推论',
  src=source_links(('Lingo 官网 ↗','https://www.hellolingo.com/'),('FDA 510(k) K233655 ↗','https://www.accessdata.fda.gov/cdrh_docs/pdf23/K233655.pdf')))

# P10 Muse - USER / CONTEXT / PAIN
S(10,'CASE STUDY','01','Muse 2 — 用感官反馈辅助自我调节',
  case_layout(
    detail('01 / USER','用户','希望开始或持续冥想练习、改善自我觉察的普通成年人。') +
    detail('02 / CONTEXT','场景','工作或学习间隙，在安静环境戴上头带、闭眼、听耳机中的冥想反馈。') +
    detail('03 / PAIN POINT · 真实声音','核心痛点：从看不到进步，所以坚持不下来',
      'Wareable 评测者原话：「试过约 10 次把冥想变成习惯，常常 2–3 天就退出，最多坚持一个月。冥想对我没有回报，看不到即时改善的无聊难以忍受，有时练习中还会焦虑。」'),
    official(C+'muse2/v4-m2-gal-woman-1362.webp','Muse 2 官方佩戴场景',
      'choosemuse 官方场景图 · <a href="https://choosemuse.com/products/muse-2" target="_blank" rel="noopener">原始出处 ↗</a>',
      link='https://choosemuse.com/products/muse-2')),
  note='买单理由：不是想被量化，是想被「扶着走完前 30 天」。用户买的不是脑电数据，而是「一个能让我坚持、能让我看见自己在进步的理由」。',
  subtitle='02 / REGULATING · 工业界 / 问题定义',
  src=source_links(('Muse 2 官网 ↗','https://choosemuse.com/products/muse-2'),('2025 综述 ↗','https://pmc.ncbi.nlm.nih.gov/articles/PMC12046271/')))

# P11 Muse - SOLUTION + APPRECIATION
S(11,'CASE DECONSTRUCTION','01','Muse 2 — 解决方案与设计品鉴',
  case_layout(
    detail('04 / SOLUTION','Solution','干电极脑电头带 + App + 声景；先校准，再以实时反馈引导练习，结束后显示练习记录。') +
    detail('FORM & ERGONOMICS','品鉴：造型与人因','头带绕过额头和耳部，传感电极的皮肤接触要求共同决定造型；练习时无需一直盯屏。') +
    detail('INTERACTION','品鉴：交互与张力','把 Active / Neutral / Calm 映射成天气、风浪等声音；结束后显示状态时长与曲线。张力：奖励机制会打扰「去中心化」的觉察吗？'),
    '<div class="visualstack">' +
    official(C+'muse2/v4-m2-gal-sensors-1362.webp','Muse 2 官方传感器位置图','官方传感器示意图',link='https://choosemuse.com/products/muse-2') +
    official(C+'muse2/v4-pdp-app-mind-981.webp','Muse App 状态界面','官方 App 状态反馈界面',link='https://choosemuse.com/products/muse-2') + '</div>'),
  note='第一次练习被具体记录：5 分钟调了 3 次头带，听到雨声变大（提示走神）反而更焦虑，拿到 21% calm，而 App 显示新手平均 41%——新手被「排名」打击，这本身就是设计张力点。',
  subtitle='02 / REGULATING · 为什么做成这样？',
  src=source_links(('Muse 2 官网 ↗','https://choosemuse.com/products/muse-2'),('2025 综述 ↗','https://pmc.ncbi.nlm.nih.gov/articles/PMC12046271/')))

# P12 Muse - SENSOR / VALIDATION / INSIGHT / BUY
S(12,'CASE INSIGHT','01','Muse 2 — 从机制到洞察',
  case_evidence([
    ('05 / SENSOR × BEHAVIOR','传感器与行为',
     'EEG（额部、耳后电极）采集电活动，PPG 采集脉搏，陀螺仪与加速度计感知移动；算法对脑电做状态分类，而非读取思想或真实情绪。'),
    ('06 / RESULT & VALIDATION','结果与验证',
     '2025 年消费级冥想神经反馈系统综述与荟萃分析：目前证据不足以支持消费级设备能调控脑活动并深化冥想的断言。'),
    ('07 / DESIGN INSIGHT','设计洞察',
     '数据不是体验；低干扰的感官隐喻可以帮助用户理解抽象信号。<br/><br/><b>迁移：</b>用呼吸或拉伸传感器驱动声景，测试反馈是否易理解、是否干扰练习。')]) +
  takeaway('用户为谁买单 · 一个伦理张力',
    '真正让人回来的是徽章、calm 百分比趋势、打破自己纪录——「让冥想感觉像在练一项技能」。但评测者也承认：「后来我发现自己在追分数而不是真的在场，技能没有迁移到不戴设备的练习里。」'),
  note='阻力反推造型：价格 $212.49 硬件 + $109.99/年，连接问题最常见（每周几次连不上），硬质头带在深呼吸/下颌移动时电极抬起导致信号丢失——这解释了为什么 Muse S 改用织物张力。买单画像：数据控 + 屡屡失败的冥想新手，不是专业冥想者。事实边界：EEG 分类 ≠ 读心；体验反馈来自评测者自述，不构成疗效证据。',
  subtitle='02 / REGULATING · 区分事实、证据与设计推论',
  src=source_links(('Muse 2 官网 ↗','https://choosemuse.com/products/muse-2'),('2025 综述 ↗','https://pmc.ncbi.nlm.nih.gov/articles/PMC12046271/')))

# P13 Sword - USER / CONTEXT / PAIN (two-sided)
S(13,'CASE STUDY','01','Sword Health / Move — 设计持续运行的健康服务',
  case_layout(
    detail('01 / USER','用户（双边）','通过雇主或健康计划获得服务、活动不足或有轻度疼痛的成员；服务端还有物理健康专家。') +
    detail('02 / CONTEXT','场景','在家、工作间隙或日常出行中执行短时运动，随时查看计划并与专家沟通。') +
    detail('03 / PAIN POINT · 两套买单逻辑','核心痛点：用方与买方不同',
      '用方：轻微疼痛被忽视→拖成慢性疼痛。「能跳起来追着孩子跑、不再漏尿」——买的是具体生活能力的恢复。<br/>买方（雇主）：3.3x ROI、每人每年省 $1,663 肌骨支出——买的是可量化的成本下降。'),
    official(C+'sword_move/sword_move_band_with_sword_app_interface_showing_move_program_and_exercises_png_8a76e10892.png','Sword Move 官方穿戴设备与 App 界面',
      'Sword 官方图 · <a href="https://sword.com/solutions/move" target="_blank" rel="noopener">原始出处 ↗</a>',
      link='https://sword.com/solutions/move')),
  note='Product Sense 教学点：同一个产品有两层用户——付钱的人和用的人，痛点完全不同。33% 腰痛患者 12 个月内复发，50% 肌骨问题源于久坐，3/4 成人运动不足。用方痛点不是抽象的「健康」，而是「抱不起孩子 / 久坐腰疼 / 想运动又怕伤」这些具体时刻。',
  subtitle='03 / MANAGING · 工业界 / 问题定义',
  src=source_links(('Sword Move ↗','https://sword.com/solutions/move'),('RCT（非 Move）↗','https://pubmed.ncbi.nlm.nih.gov/37420107/')))

# P14 Sword - SOLUTION + APPRECIATION
S(14,'CASE DECONSTRUCTION','01','Sword — 解决方案与服务品鉴',
  case_layout(
    detail('04 / SOLUTION','Solution','需求评估 → 匹配专家 → 周计划 → 居家行动 → 数据同步 → 复盘与调整。硬件可选，服务是核心。') +
    detail('SERVICE VIEW','品鉴：服务视角','用户与专业人员双角色、服务触点与反馈闭环——讲成软件 + 服务，不要讲成单独的智能手表。') +
    detail('INTERACTION','品鉴：交互与产品细节','活动完成环、步数与每周任务把远期目标拆成可执行的小行动；消息入口连接真人支持。'),
    '<div class="visualstack">' +
    official(C+'sword_move/sword_app_move_weekly_plan_77a4ed9fe3.png','Sword App 每周计划界面','官方 App 周计划界面',link='https://sword.com/solutions/move') +
    official(C+'sword_move/diagram_showing_sword_move_features_and_advantages_desktop_ea3863a34a.png','Sword Move 官方服务流程图','官方服务流程图',link='https://sword.com/solutions/move') + '</div>'),
  note='服务的不可替代性：Physical Health Specialist 必须有物理治疗博士（DPT）学位、平均 6 年经验；无限次 App/视频/电话沟通。为什么不是纯 App？因为「缺指导、不知道下一步」这个痛点的解法是真人问责（accountability），算法无法完全替代。',
  subtitle='03 / MANAGING · 为什么做成这样？',
  src=source_links(('Sword Move ↗','https://sword.com/solutions/move'),('RCT（非 Move）↗','https://pubmed.ncbi.nlm.nih.gov/37420107/')))

# P15 Sword - SENSOR / VALIDATION / INSIGHT / BUY
S(15,'CASE INSIGHT','01','Sword — 从机制到洞察',
  case_evidence([
    ('05 / SENSOR × BEHAVIOR','传感器与行为',
     'Move 记录步数、心率和活动趋势（具体规格未在所引官网公布，常见方案为 PPG 与加速度计——须标明为推测）；步行、力量及灵活性练习、与专家沟通。'),
    ('06 / RESULT & VALIDATION','结果与验证',
     '官网披露成员自述体验与内部数据；未找到可直接归因于 Move 的独立随机试验证据。Sword 2023 慢性腰痛 RCT 属相关方案，不等同 Move 验证。'),
    ('07 / DESIGN INSIGHT','设计洞察',
     '不要只设计健康数据的显示，要设计数据如何驱动下一次服务行动。<br/><br/><b>迁移：</b>分别画「用户旅程」和「买方价值主张」，理解一个健康产品可能有两个客户。')]) +
  takeaway('买方账本（需标明来源与利益关系）',
    '官方数据：3/4 成人运动不足，久坐使肌骨风险 +50%，1/3 肌骨问题可通过规律运动预防；$500/人上限、3.3x 毛 ROI、每人每年省 $1,663——这是厂商委托/认证研究，不当作独立结论。'),
  note='事实边界：核对 Move 与后续 Pulse 的版本区别；RCT 不可直接归因于 Move；3.3x ROI 为厂商委托/认证研究，需标明来源与利益关系。',
  subtitle='03 / MANAGING · 区分事实、证据与设计推论',
  src=source_links(('Sword Move ↗','https://sword.com/solutions/move'),('RCT（非 Move）↗','https://pubmed.ncbi.nlm.nih.gov/37420107/')))

# P16 ChewBit - RESEARCH GAP / PROPOSAL
S(16,'CASE STUDY','01','ChewBit — 重构虚拟进食体验',
  split(
    '<div class="eyebrow accent">04 / SIMULATING · 学术界</div>'
    '<h2 class="question">VR 已能模拟视觉与声音，<br/>但食物质地呢？</h2>'
    '<p class="lead"><b>研究问题：</b>食物的机械质地仍难以重现；口内装置还涉及舒适、卫生与可靠性。</p>'
    '<p class="lead"><b>研究贡献：</b>面部佩戴式气动触觉接口（on-face pneumatic haptic interface），通过下颌运动追踪与可调节的动觉力反馈模拟食物质地。</p>'
    '<p class="small">Liu et al., SIGGRAPH Asia 2025 Emerging Technologies · DOI 10.1145/3757373.3763764</p>',
    photo(O+'chewbit-eating.jpg','ChewBit 论文原图：用户佩戴装置进食场景','ChewBit 论文原图 · 用户进食场景',poster=True), case=True),
  note='必须基于原论文重写：只用原论文图或作者发布图，不生成产品假图。应用原型用于虚拟社交进食、食物体验设计，以及咀嚼功能有限者的康复探索——康复是探索，不是已验证疗效。',
  subtitle='04 / SIMULATING · 学术界 / 研究问题',
  src=source_links(('ChewBit 论文 PDF ↗','https://neoluxqq.github.io/assets/pdf/ChewBit-20251215.pdf'),('DOI ↗','https://doi.org/10.1145/3757373.3763764')))

# P17 ChewBit - DECONSTRUCTION (texture + system chain)
S(17,'CASE DECONSTRUCTION','01','ChewBit — 体验解构与气动重构',
  case_evidence([
    ('HARDNESS / 硬度','让食物形变或破裂需要的力',
     '充气形成压缩阻力，释压改变力曲线。'),
    ('COHESIVENESS / 内聚性','类似弹簧的抗形变感',
     '充气形成闭口时的压缩阻力。'),
    ('STICKINESS / 黏性','分离食物所需克服的黏附力',
     '抽气形成张口时的拉力。')]) +
  '<div class="chain" style="margin-top:18px">'
  '<div><span>INPUT</span><strong>下颌追踪</strong><small>双轴摇杆</small></div>'
  '<div><span>PROCESS</span><strong>虚拟咀嚼</strong><small>Unity / Quest 3 / Arduino</small></div>'
  '<div><span>OUTPUT</span><strong>气动力反馈</strong><small>注射器式气室、气泵与阀门</small></div></div>'
  + takeaway('DESIGN INSIGHT','把复杂的主观感官体验拆成可控制的物理属性；学术创新来自对日常感受的解构，而非复杂工程堆叠。'),
  note='系统链路：INPUT 下颌追踪（双轴摇杆）→ PROCESS 虚拟咀嚼（Unity / Meta Quest 3 / Arduino）→ OUTPUT 气动力反馈（注射器式气室、气泵与阀门）。结果：原论文展示系统与应用原型，未报告临床康复试验。红线：不得混入同团队其他研究（如 VirCHEW Reality）的结果；不得把咀嚼康复应用构想称为已验证的临床疗效。',
  subtitle='04 / SIMULATING · 体验解构 + 系统链路',
  src=source_links(('ChewBit 论文 PDF ↗','https://neoluxqq.github.io/assets/pdf/ChewBit-20251215.pdf'),('预览图 ↗','https://neoluxqq.github.io/assets/img/publication_preview/ChewBit-preview.webp')))

# P18 GER
S(18,'EXTENSION','01','GER Mood Sweater — 可穿戴艺术',
  case_layout(
    detail('SENSOREE / ART & TECHNOLOGY','身体数据成为表达媒介',
      '手部皮肤电传感器将生理唤醒变化映射至高领的 LED 色彩；碗状领口把光反射给穿戴者，也向他人展示。') +
    detail('APPRECIATION','品鉴','领口既是服装造型也是显示界面；身体、材料、光与社交表达在同一件作品中融合。') +
    detail('BOUNDARY','设计边界','皮肤电（EDA）反映生理唤醒，不等于具体情绪；公开展示身体信号需要考虑用户的同意、控制与隐私。'),
    photo(O+'ger-wired.jpg','GER Mood Sweater 官方作品图','SENSOREE 官方作品图 · <a href="https://www.sensoree.com/artifacts/ger-mood-sweater/" target="_blank" rel="noopener">原始出处 ↗</a>',poster=True)),
  note='讲者要求：衣服这个相对艺术化的案例，放在前面四个案例之后，再单独总结。作用：说明「身体信号可以成为艺术表达媒介」，作为四个产品案例之外的美学参照，不做七维分析。',
  subtitle='拓展案例 / 实验性时尚与身体交互',
  src=source_links(('SENSOREE 项目主页 ↗','https://www.sensoree.com/artifacts/ger-mood-sweater/')))

# P19 seven dimensions
S(19,'METHODOLOGY','01','案例鉴赏：七个分析维度',
  '<div class="methodgrid">'
  + ''.join(f'<article class="detail"><div class="eyebrow">{n:02d}</div><h3>{h}</h3><p>{p}</p></article>' for n,(h,p) in enumerate([
     ('用户','谁在使用？谁提供服务？'),('场景','什么时候、什么环境、什么任务？'),
     ('核心痛点','真正的需求与使用阻力是什么？'),('Solution','造型、人因、材料、体验与服务为何这样设计？'),
     ('传感器与行为','测到什么、推断什么、如何反馈？'),('结果与验证','有什么证据？功能验证还是临床效果？'),
     ('设计 Insight','什么可复用？在新场景下如何验证？')],1)) + '</div>',
  note='后续 Muse / Sword / ChewBit 严格沿用同一七维框架（ChewBit 按论文结构改为研究问题/贡献/体验解构/系统链路/结果）。',
  subtitle='从观察事实到解释设计决策，再抽象可迁移策略。')

# P20 four layers
S(20,'METHODOLOGY','01','从观察到洞察。',
  '<div class="cards four">'
  '<article><div class="eyebrow">事实 / FACT</div><h3>公开写明的内容</h3><p>「官方资料显示……」产品/论文公开写明的内容。</p></article>'
  '<article><div class="eyebrow">证据 / EVIDENCE</div><h3>验证等级</h3><p>「技术性能验证 / 用户体验研究 / 临床效果证据」——不同等级不可混用。</p></article>'
  '<article><div class="eyebrow">设计解读</div><h3>对设计决策的解释</h3><p>「从设计角度看，这样做可能是为了……」</p></article>'
  '<article><div class="eyebrow">可迁移假设</div><h3>对学生项目的启发</h3><p>「换到 XX 场景可以尝试……需要验证」</p></article></div>'
  + takeaway('纪律','不得把技术性能验证讲成临床疗效，不得把原型展示讲成已验证疗效；不虚构数据、型号、传感器规格。'),
  note='证据等级不可混用：监管许可（如 FDA 510(k)）、技术验证、用户体验研究、临床效果（RCT）是不同等级。')

# ---------- LEVEL 02 P21-P34 ----------
S(21,'CHAPTER','02','可穿戴设备中的人机交互',
  '<div class="split"><div><div class="eyebrow accent">LEVEL 02 / BUILD</div>'
  '<h2 class="question">从身体行为，<br/>到机器感知，<br/>再到真实世界的反馈。</h2></div>'
  '<div><div class="statement">02</div><p class="lead">上一章我们看见了体验。现在拆开它——机器无法直接理解「疲劳」「专注」「动作正确」，它需要可测量的信号与解释规则。</p>'
  '<p class="lead">培养：Technical Literacy（技术素养）。</p></div></div>')

S(22,'BACKGROUND','02','机器如何理解身体？',
  '<div class="split"><div><div class="statement">Measure what<br/>matters.</div>'
  '<p class="lead">从健康目标出发，寻找可以测量的行为特征。身体位置（头 / 手 / 身）→ 可采集信号 → 反馈方式，三者一一对应。</p></div>'
  '<div>' + cards([('HEAD','头部','眼动 / 语音 / 脑电 / 姿态 → 显示 / 声音 / 振动'),
                   ('HAND','手与腕','触摸 / 按压 / 脉搏 / 手势 → 振动 / 光 / 冷热'),
                   ('BODY','身体与下肢','姿态 / 肌电 / 呼吸 / 压力 → 力反馈 / 声光 / 机械动作')]) + '</div></div>',
  subtitle='从健康目标出发，寻找可以测量的行为特征。')

S(23,'CASE STUDY','02','Apple Vision Pro.',
  split('<div class="eyebrow accent">CASE 01 / SPATIAL INPUT</div>'
        '<h2 class="question">看向按钮，再捏合手指。<br/>机器怎么知道你想点它？</h2>'
        '<p class="lead"><b>事实：</b>眼动摄像头与红外光源、外部摄像头与空间感知组件，配合计算处理，让注视和手势成为交互输入。</p>'
        '<p class="small">互补输入——眼动定位意图目标，手势确认操作。</p>',
        photo(C+'visionpro/VisionPro-eye-tracking.jpg','Apple Vision Pro 眼动追踪官方图',
              'Apple 官方眼动追踪图 · <a href="https://www.apple.com/apple-vision-pro/specs/" target="_blank" rel="noopener">技术规格 ↗</a>'), case=True),
  note='输入链路：行为（注视/捏合）→ Sensor（眼动/外部相机）→ Processor（目标与手势识别）→ Output（界面响应/显示与声音）。设计约束：校准、遮挡、视线误触、权限与数据保护。Make it 低门槛替代：用摄像头 + MediaPipe 实现手势触发，但不等同眼动追踪。素材用官方真实产品图与技术规格，不要用概念图冒充拆机图。',
  src=source_links(('Apple Vision Pro 技术参数 ↗','https://www.apple.com/apple-vision-pro/specs/')))

S(24,'CASE DECONSTRUCTION','02','From gesture to action.',
  case_evidence([
    ('INPUT','行为 → 传感器','注视 / 捏合 → 眼动摄像头、红外光源、外部相机与空间感知。'),
    ('PROCESS','处理 → 决策','目标与手势识别；把注视点映射为意图目标，把捏合映射为确认操作。'),
    ('OUTPUT & CONSTRAINT','输出 → 约束','界面响应 / 显示与声音；校准、遮挡、误触、权限与数据保护。')]) +
  '<div class="visualstack" style="margin-top:16px">' +
  official(C+'visionpro/VisionPro-hands.jpg','Apple Vision Pro 手势官方图','Apple 官方手势输入图',link='https://www.apple.com/apple-vision-pro/specs/') +
  official(C+'visionpro/VisionPro-sensors-mapping.jpg','Apple Vision Pro 传感器分布官方图','Apple 官方传感器分布图',link='https://www.apple.com/apple-vision-pro/specs/') + '</div>'
  + takeaway('TAKEAWAY','先定义任务与行为，再选择能够测量该行为的技术。'),
  note='Make it 低门槛：用摄像头 + MediaPipe 实现手势触发（词典第二入口 assets/mediapipe/mediapipe-guide/index.html），明确不等同眼动追踪。',
  src=source_links(('Apple Vision Pro 技术参数 ↗','https://www.apple.com/apple-vision-pro/specs/')))

S(25,'CASE STUDY','02','Oura Ring 4.',
  split('<div class="eyebrow accent">CASE 02 / DAILY BIOSENSING</div>'
        '<h2 class="question">一个戒指，<br/>如何知道你昨晚睡得怎么样？</h2>'
        '<p class="lead"><b>事实：</b>内侧光学传感器、温度传感器与运动感知连续采集生理与活动信号；App 结合算法估计睡眠与恢复相关指标。</p>'
        '<p class="small">首饰化设计——无屏幕、传感器内置；贴合度影响信号质量。</p>',
        photo(O+'oura-lifestyle.jpg','Oura Ring 4 官方佩戴场景','Oura 官方佩戴场景 · <a href="https://ouraring.com/oovalife" target="_blank" rel="noopener">出处 ↗</a>'), case=True),
  note='关键区分：PPG 是光学脉搏信号，睡眠阶段是模型估计——测量不等于推断。素材用官方真实产品图与传感器位置图；原 HTML 的是「原创结构示意（非 Oura 拆机图）」，须标明，不能冒充拆机图。锁定课程所需的 Ring 4，避免与官网当前主推 Ring 5 混淆。',
  src=source_links(('Oura Ring 4 ↗','https://support.ouraring.com/hc/en-us/articles/33045011508115-Oura-Ring-4')))

S(26,'CASE DECONSTRUCTION','02','From signal to meaning.',
  case_evidence([
    ('SENSOR','身体 → 传感器','脉搏 / 温度 / 动作 → PPG / 温度 / 加速度。'),
    ('PROCESSOR','处理 → 推断','去噪 / 特征 / 推断；睡眠与恢复指标是算法估计结果。'),
    ('OUTPUT','输出 → 边界','趋势 / 睡眠与恢复指标。PPG ≠ 睡眠阶段真值。')]) +
  '<div class="visualstack" style="margin-top:16px">' +
  official(O+'oura-angle.jpg','Oura Ring 4 官方产品图','Oura 官方产品图 · <a href="https://ouraring.com/oovalife" target="_blank" rel="noopener">出处 ↗</a>',link='https://ouraring.com/oovalife') +
  official(C+'oura_ring4/Oura4-card-1.png','Oura Ring 4 官方特性图','Oura 官方特性图',link='https://ouraring.com/oovalife') + '</div>'
  + takeaway('TAKEAWAY','同一信号可以被多种方式解释，算法结果并不等于真实身体状态。学生原型：指尖 PPG 模块 + 微控制器，先展示波形或节律。'),
  src=source_links(('Oura Ring 4 ↗','https://support.ouraring.com/hc/en-us/articles/33045011508115-Oura-Ring-4')))

S(27,'HANDS-ON PRACTICE','02','HEAD / HAND / BODY',
  '<div class="split"><div>'
  '<div class="eyebrow accent">10 MIN / THREE TEAMS</div>'
  '<h2 class="question">挖掘身边的传感器与执行器。</h2>'
  '<p class="lead">全班分头、手、身三组，先发散、不急着判断答案；从日常设备与身体行为出发，尽量不重复。每人提交最多 3 组「行为—可测信号—传感器—反馈（执行器）」。</p>'
  '<div class="timer" data-timer="600"><strong>10:00</strong><button data-start="">开始计时</button><button data-reset="">重置</button></div>'
  '</div><div>' + cards([('HEAD','头','眼动、语音、脑电、头部姿态'),('HAND','手与腕','触摸、按压、脉搏、手势'),('BODY','身体与下肢','姿态、肌电、呼吸、压力')]) + '</div></div>',
  note='流程：个人发散 → 小组共创白板记录 → 每组分享最有意思的一个组合 → 教师现场归类。工具：下一页白板（复制/清空/计时），也可用纸质便利贴。')

S(28,'HANDS-ON WORKSPACE','02','三组共创白板。',
  '<div class="workgrid">'
  '<div><div class="eyebrow">TEAM 01</div><h3>HEAD · 头</h3><textarea data-store="sensor0" placeholder="身体行为 / 信号 / Sensor / Actuator 例如：____________"></textarea></div>'
  '<div><div class="eyebrow">TEAM 02</div><h3>HAND · 手</h3><textarea data-store="sensor1" placeholder="身体行为 / 信号 / Sensor / Actuator 例如：____________"></textarea></div>'
  '<div><div class="eyebrow">TEAM 03</div><h3>BODY · 身</h3><textarea data-store="sensor2" placeholder="身体行为 / 信号 / Sensor / Actuator 例如：____________"></textarea></div></div>'
  '<div class="actions"><button data-copy="sensor">复制三组记录</button><button data-clear="sensor">清空记录</button>'
  '<span>现场记录 / 也可使用纸质便利贴</span></div>',
  subtitle='由各组分享最有意思的一个组合；教师现场归类。')

S(29,'KNOWLEDGE LIBRARY','02','Sensor &amp; Actuator Dictionary.',
  '<div class="cards three">'
  '<article><div class="eyebrow">HEAD</div><h3>头部</h3><p>眼动、语音、脑电、头部姿态 → 显示 / 声音 / 振动</p></article>'
  '<article><div class="eyebrow">HAND</div><h3>手与腕</h3><p>触摸、按压、脉搏、手势 → 振动 / 光 / 局部冷热</p></article>'
  '<article><div class="eyebrow">BODY</div><h3>身体与下肢</h3><p>姿态、肌电、呼吸、压力 → 力反馈 / 声光 / 机械动作</p></article></div>'
  '<div class="dictionary"><div><h3>打开已提供的两个本地词典（断网可用）</h3>'
  '<p>主入口：可穿戴 HCI 硬件字典（17 传感器 / 10 执行器 / 12 位点）；补充：MediaPipe × TouchDesigner 摄像头检测图解。上方仅是课堂索引，不是词典本体。</p></div>'
  '<a class="dictlink" href="assets/可穿戴HCI硬件字典.html" target="_blank" rel="noopener">可穿戴 HCI 硬件字典 ↗</a>'
  '<a class="dictlink" href="assets/mediapipe/mediapipe-guide/index.html" target="_blank" rel="noopener">MediaPipe 图解 ↗</a></div>',
  note='两个词典已下载到本地 assets：assets/可穿戴HCI硬件字典.html（与课程关系最紧密的主词典，含数据往返/从身体反查器件/实时调用台/四个闭环配方/常见坑）；assets/mediapipe/mediapipe-guide/index.html（摄像头检测 + TouchDesigner 可视化补充）。均为本地入口，断网可用。')

S(30,'METHODOLOGY','02','Sensor → Processor → Actuator',
  '<div class="chain"><div><span>01</span><strong>Sensor</strong><small>把物理量转换为信号</small></div>'
  '<div><span>02</span><strong>Processor</strong><small>采样 / 滤波 / 特征 / 决策</small></div>'
  '<div><span>03</span><strong>Actuator</strong><small>把控制信号转换为反馈</small></div></div>'
  + '<div class="iot-wrap" style="margin-top:20px">'
  + photo(A+'diagrams/IoT-architecture.png','IoT 全链路架构图：传感器到数据分析',
          'IoT 全链路：Sensor / Actuator → MCU → 无线通信 → App → 网络 → Server → Database → Analytics')
  + '</div>'
  + takeaway('DESIGN TAKEAWAY','IoT 是可选的连接层：本地闭环接上网络后，信号继续经 App、网络、服务器到数据库与分析；但本地「感知—计算—反馈」不一定需要联网。不要把嵌入式设备都称为 IoT。'),
  note='IoT 图只作一句话带过，不展开：A Sensor → C Processor/MCU → D Wireless communication → E Smartphone App → F Mobile Network → G Server → H Database → I Data Analytics；B Actuator 把反馈作用回身体。注意 D 无线通信是双向的——这条链把硬件最小结构接到云端与数据分析。课堂重心仍在本地闭环。',
  subtitle='硬件系统的最小结构 + IoT 链路全景（一句带过）')

S(31,'METHODOLOGY','02','从原始信号到数据含义。',
  '<div class="chain"><div><span>01</span><strong>Raw Signal</strong><small>加速度 / 电压 / 光强 / 压力变化</small></div>'
  '<div><span>02</span><strong>Feature</strong><small>频率 / 峰值 / 时间间隔 / 运动幅度</small></div>'
  '<div><span>03</span><strong>Interpretation</strong><small>步数 / 呼吸频率 / 活动模式</small></div>'
  '<div><span>04</span><strong>Validation</strong><small>与参考数据或用户报告比较</small></div></div>'
  + takeaway('边界','生理、行为、心理不是同一类数据；心理体验也可借助自述、访谈与量表研究。EDA 反映生理唤醒而非具体情绪；HRV 是心搏间期变异性，不能单独诊断压力。'),
  note='Oura、Embr Wave 可作为具体知识点图谱的技术素材，但不再展开完整案例解析（LiqMetCraft 已按讲者要求移除）。')

S(32,'METHODOLOGY','02','Human – Machine – Data.',
  '<div class="chain"><div><span>01</span><strong>Human</strong><small>需求与目标行为</small></div>'
  '<div><span>02</span><strong>Sensing</strong><small>可测特征 + 传感器</small></div>'
  '<div><span>03</span><strong>Computing</strong><small>数据处理 + 规则</small></div>'
  '<div><span>04</span><strong>Feedback</strong><small>执行器 + 感官体验</small></div></div>'
  + takeaway('设计路径','任务目标 → 人的动作与行为 → 提取特征 → 选择传感器 → 设计反馈 → 原型测试。从人出发，回到人。'),
  note='闭环：用户理解反馈、采取行动，形成下一轮身体行为。')

S(33,'EXTENSION','02','师门拓展：从面部到下肢的力反馈',
  '<div class="split">'
  '<div>' + photo(A+'posters/ChewBit-poster-v1.1.jpg','ChewBit 师门海报','ChewBit · 面部气动触觉 · 师门海报',poster=True)
  + '<p class="small">ChewBit：面部气动触觉接口，模拟食物质地。</p></div>'
  '<div>' + photo(A+'posters/WeightedWalking-poster-v1.1.jpg','Weighted Walking 师门海报','Weighted Walking · 下肢风扇力反馈 · 师门海报',poster=True)
  + '<p class="small">Weighted Walking / PropelWalker：小腿涵道风扇模拟流体中的浮力与阻力。</p></div></div>'
  + takeaway('讲述要点','执行器如何让虚拟环境作用于真实身体？从 ChewBit（面部气动）到 Weighted Walking（下肢气流），看「力反馈」如何作用于不同身体部位。'),
  note='讲者确认：三张师门海报只用 ChewBit 与膝盖（下肢力反馈）两个，移除 LiqMetCraft。Weighted Walking：Ke, Cai, Xu, Zhu, SIGGRAPH Asia 2021 ET, DOI 10.1145/3476122.3484842；完整版 PropelWalker, IEEE TVCG, DOI 10.1109/TVCG.2022.3205181。可达 27N、0.85s，用户 94.2% 准确率区分干地/水/泥/沙。PDF 为 ACM/IEEE 付费，403 无法合法下载，用官方项目图 assets/papers/PropelWalker-project.jpg + 海报 + DOI/摘要讲述。素材为真实师门研究，不能虚称为已验证医疗产品。',
  src=source_links(('Weighted Walking ↗','https://doi.org/10.1145/3476122.3484842'),('MEI Lab 论文库 ↗','https://meilab-hk.github.io/publication.html'),('PropelWalker 项目页 ↗','https://meilab-hk.github.io/projectpages/propelwalker.html')))

S(34,'INTERMISSION','02','Take a break.',
  '<div class="cover-main"><div class="eyebrow">10 MIN / DEMO</div>'
  '<div class="contacthero">休息<span>.</span></div>'
  '<p class="lead">传感器与 Demo 试玩。计时器可重置。</p>'
  '<div class="timer" data-timer="600"><strong>10:00</strong><button data-start="">开始计时</button><button data-reset="">重置</button></div></div>',
  dark=True)

# ---------- LEVEL 03 P35-P48 ----------
S(35,'CHAPTER','03','可迁移的游戏化机制',
  '<div class="split"><div><div class="eyebrow accent">LEVEL 03 / ENGAGE</div>'
  '<h2 class="question">为什么游戏里的重复、<br/>挑战与成长，<br/>会让我们愿意继续？</h2></div>'
  '<div><div class="statement">03</div><p class="lead">培养 Experience Design Thinking。<br/><br/>特殊教学顺序：轻松开场 → 先练习 → 初步归纳 → 应用案例 → 最终方法论 → 拓展。</p>'
  '<p class="small">纪律：练习开始前，不公布机制答案。</p></div></div>')

S(36,'BACKGROUND','03','为什么你还想再来一局？',
  '<div class="gamewall">'
  '<div>原神<span>探索 / 收集</span></div><div>MINECRAFT<span>创造 / 自主</span></div>'
  '<div>王者荣耀<span>协作 / 竞争</span></div><div>星露谷物语<span>养成 / 成长</span></div>'
  '<div>HADES<span>挑战 / 重试</span></div><div>集合啦！动物森友会<span>经营 / 陪伴</span></div></div>'
  '<p class="small">游戏名称排版作为课堂引导，非官方 Logo；先不公布机制答案，点下方按钮揭示提示。</p>'
  '<button id="revealGames">显示 / 隐藏机制提示</button>',
  subtitle='想一想你自己平时玩的游戏。什么让你愿意不断回来？')

S(37,'HANDS-ON PRACTICE','03','拆解你最喜欢的游戏。',
  '<div class="split"><div>'
  '<div class="eyebrow accent">8 MIN / 三步</div>'
  '<h2 class="question">从自己的游戏经验出发，<br/>不需要记住任何理论模型。</h2>'
  '<div class="timer" data-timer="480"><strong>08:00</strong><button data-start="">开始计时</button><button data-reset="">重置</button></div>'
  '</div><div>' + cards([('01 / RECALL','回忆','一个具体让你上头的体验。'),
                         ('02 / EXTRACT','拆解','我做了什么？游戏给我什么反馈？为什么还想继续？'),
                         ('03 / GROUP','归类','合并类似机制，想对应的心理动机。')]) + '</div></div>')

S(38,'HANDS-ON WORKSPACE','03','把游戏机制贴上来。',
  '<div class="workgrid">'
  '<div><div class="eyebrow">WHAT</div><h3>游戏与行为</h3><textarea data-store="game0" placeholder="什么游戏 / 我做了什么 例如：____________"></textarea></div>'
  '<div><div class="eyebrow">WHY</div><h3>机制与动机</h3><textarea data-store="game1" placeholder="它给我什么反馈 / 为什么想继续 例如：____________"></textarea></div>'
  '<div><div class="eyebrow">WHERE ELSE</div><h3>迁移设想</h3><textarea data-store="game2" placeholder="能否用到健康场景 例如：____________"></textarea></div></div>'
  '<div class="actions"><button data-copy="game">复制记录</button><button data-clear="game">清空记录</button>'
  '<span>教师现场合并相似机制</span></div>')

S(39,'SYNTHESIS','03','从游戏经验提取机制。',
  '<div class="cards three">'
  '<article><div class="eyebrow">01</div><h3>收藏 / 随机</h3><p>好奇、期待、发现</p></article>'
  '<article><div class="eyebrow">02</div><h3>养成 / 陪伴</h3><p>情感联结、照顾</p></article>'
  '<article><div class="eyebrow">03</div><h3>挑战 / 成长</h3><p>能力感、逐步掌握</p></article>'
  '<article><div class="eyebrow">04</div><h3>探索 / 创造</h3><p>自主、表达、发现</p></article>'
  '<article><div class="eyebrow">05</div><h3>叙事 / 代入</h3><p>使命感、身份、意义</p></article>'
  '<article><div class="eyebrow">06</div><h3>协作 / 社交</h3><p>归属、共同目标</p></article></div>'
  + takeaway('TAKEAWAY','先归纳，后给理论：游戏机制 → 人类动机 → 体验设计策略。积分、徽章、排行榜只是表现形式，不是所有体验的答案。'),
  note='基于课堂归纳，不先给理论模型。')

S(40,'CONCEPT','03','Game ≠ Gamification.',
  '<div class="split"><div><div class="statement">GAME.</div>'
  '<p class="lead">以游戏活动本身为核心体验。挑战、规则、反馈和目标共同构成玩法。</p></div>'
  '<div><div class="statement">GAMIFICATION.</div>'
  '<p class="lead">在非游戏情境中借用游戏设计要素，以支持某个现实目标。</p></div></div>'
  + takeaway('DESIGN TAKEAWAY','从用户真实需求出发，选择合适机制，而不是为了游戏化而游戏化。'),
  note='边界：区分健康导向游戏与严格意义的游戏化；Pokémon Sleep 兼有游戏属性，不硬套定义。')

# P41 Pokemon Sleep
S(41,'CASE STUDY','03','Pokémon Sleep.',
  split('<div class="eyebrow accent">CASE 01 / DAILY HEALTH BEHAVIOR</div>'
        '<h2 class="question">把睡觉变成<br/>明早值得期待的事。</h2>'
        '<p class="lead">睡眠记录影响可以发现的宝可梦睡姿；收集图鉴形成长期探索目标。这里分析的是睡眠行为与游戏反馈如何建立联系。</p>'
        '<p class="small">机制：SLEEP → DISCOVER（睡眠记录 / 新发现 / 图鉴进度）</p>',
        photo(C+'pokemon_sleep/PokemonSleep-keyvisual.webp','Pokémon Sleep 官方主视觉',
              'Pokémon Sleep 官方主视觉 · <a href="https://www.pokemonsleep.net/en/" target="_blank" rel="noopener">出处 ↗</a>'), case=True),
  note='Target 日常睡眠习惯 → Action 记录睡眠 → Reward 发现不同睡姿 → Loop 期待下一次发现。收藏与期待：将等待转化为未知的新发现。必须加入真实 UI 与关键流程（官方素材），机制示意须标明「教学示意」。',
  src=source_links(('Pokémon Sleep 官方 ↗','https://www.pokemonsleep.net/en/')))

S(42,'CASE DECONSTRUCTION','03','Design anticipation.',
  '<div class="visualstack">' +
  official(C+'pokemon_sleep/PokemonSleep-system-sleep.jpg','Pokémon Sleep 官方睡眠记录界面','官方睡眠记录界面 · <a href="https://www.pokemonsleep.net/en/" target="_blank" rel="noopener">出处 ↗</a>',link='https://www.pokemonsleep.net/en/') +
  official(C+'pokemon_sleep/PokemonSleep-system-pokemon.jpg','Pokémon Sleep 官方睡姿发现界面','官方睡姿发现界面',link='https://www.pokemonsleep.net/en/') + '</div>'
  + takeaway('TRANSFER & BOUNDARY','迁移：健康日记中可用逐步解锁的知识素材。边界：不要追求完美分数，避免为收集或排名产生睡眠焦虑。'),
  note='Takeaway：游戏化不必增加更多任务，也可以为原本的日常行为增加期待。机制图须标「教学示意」，真实界面用官方素材。',
  subtitle='期待机制：睡眠记录 → 睡姿发现 → 图鉴进度',
  src=source_links(('Pokémon Sleep 官方 ↗','https://www.pokemonsleep.net/en/')))

# P43 Switch Sports (replaces Finch)
S(43,'CASE STUDY','03','Nintendo Switch Sports.',
  split('<div class="eyebrow accent">CASE 02 / MOTION AS INPUT</div>'
        '<h2 class="question">The body is the controller.<br/>身体动作本身就是操作。</h2>'
        '<p class="lead"><b>事实（官方）：</b>任天堂 2022-04-29 发行，Joy-Con 驱动，含篮球、高尔夫、足球、排球、保龄球、网球、羽毛球、剑道 8 项运动；足球用随附腿部固定带（Leg Strap）。</p>'
        '<p class="small">同机 1–4 人本地玩，在线 1–2 人对战；在线积分可兑换虚拟形象装备、冲击 Pro League。</p>',
        photo(C+'switch_sports/SwitchSports-keyart.jpg','Nintendo Switch Sports 官方主视觉',
              '任天堂官方主视觉 · <a href="https://nintendoswitchsports.nintendo.com/" target="_blank" rel="noopener">出处 ↗</a>'), case=True),
  note='讲者确认：核心案例 Finch 替换为 Nintendo Switch Sports；原 4.11 拓展 Ring Fit Adventure 一并移除。这是「动作即输入」的极致案例——不是完成运动后拿奖励，而是运动动作本身就是游戏操作。关节角度、挥动速度、方向被 Joy-Con 的 IMU（加速度计+陀螺仪）捕捉并映射成游戏内动作。',
  src=source_links(('Switch Sports 官网 ↗','https://nintendoswitchsports.nintendo.com/'),('任天堂商店 ↗','https://www.nintendo.com/us/store/products/nintendo-switch-sports-switch/')))

S(44,'CASE DECONSTRUCTION','03','Motion as input — 机制与迁移。',
  '<div class="visualstack">' +
  official(C+'switch_sports/SwitchSports-article-basketball.jpg','Switch Sports 篮球官方图','官方篮球项目图 · <a href="https://nintendoswitchsports.nintendo.com/" target="_blank" rel="noopener">出处 ↗</a>',link='https://nintendoswitchsports.nintendo.com/') +
  official(C+'switch_sports/SwitchSports-shot-282ce6a9.jpg','Switch Sports 官方游戏截图','官方游戏截图',link='https://nintendoswitchsports.nintendo.com/') + '</div>'
  + takeaway('TRANSFER','把「健康行为本身」设计成交互输入（而非事后奖励），可用于安全、适配能力的动作训练；控制感来自映射的即时性与精确性（曲球 / 旋转这类细节反馈）。'),
  note='机制拆解：Target 想活动身体但缺少动机 → Action 挥拍/投掷/踢腿等真实动作 → Feedback 即时球路/得分/对手反应（含曲球、旋转）→ Loop 想再来一局 / 涨分 / 冲 Pro League。MECHANISM：挑战竞争 + 社交协作，收藏体现在积分兑换装备（每周轮换）。BOUNDARY：不是所有康复动作都适合竞技机制；考虑动作幅度、空间、误触与运动损伤；区分娱乐性身体活动与经过验证的康复训练，不宣称疗效。机制映射图须标「教学示意」。',
  subtitle='挑战 / 竞争 + 社交 / 协作 · 动作映射',
  src=source_links(('Switch Sports 官网 ↗','https://nintendoswitchsports.nintendo.com/'),('任天堂商店 ↗','https://www.nintendo.com/us/store/products/nintendo-switch-sports-switch/')))

S(45,'METHODOLOGY','03','从机制到设计方案。',
  '<div class="chain"><div><span>01</span><strong>Goal</strong><small>真实健康目标</small></div>'
  '<div><span>02</span><strong>Barrier</strong><small>阻力与缺口</small></div>'
  '<div><span>03</span><strong>Mechanism</strong><small>选择合适的机制</small></div>'
  '<div><span>04</span><strong>Test</strong><small>验证是否真正有帮助</small></div></div>'
  + cards([('不想坚持','叙事 / 陪伴','给行动赋予意义'),('难以开始','小目标 / 自主选择','降低参与成本'),('看不到进步','成长反馈','呈现真实可达的进展')])
  + takeaway('TAKEAWAY','先共情与验证需求，再设计游戏化机制；不要用游戏掩盖无效的服务。'))

S(46,'METHODOLOGY','03','动机工具：八角行为分析。',
  '<div class="cards eight">'
  '<article><div class="eyebrow">01</div><h3>使命与意义</h3><p>为什么值得做？</p></article>'
  '<article><div class="eyebrow">02</div><h3>发展与成就</h3><p>能否感到进步？</p></article>'
  '<article><div class="eyebrow">03</div><h3>创意与反馈</h3><p>有没有自主创造空间？</p></article>'
  '<article><div class="eyebrow">04</div><h3>所有权</h3><p>能否积累与拥有？</p></article>'
  '<article><div class="eyebrow">05</div><h3>社交与联结</h3><p>与谁建立联系？</p></article>'
  '<article><div class="eyebrow">06</div><h3>稀缺与期待</h3><p>为何想再次探索？</p></article>'
  '<article><div class="eyebrow">07</div><h3>未知与好奇</h3><p>下一步会发生什么？</p></article>'
  '<article><div class="eyebrow">08</div><h3>损失与规避</h3><p>是否在害怕失去？</p></article></div>'
  + takeaway('DESIGN TAKEAWAY','Octalysis 是设计分析启发式工具，不是医学或心理诊断量表。注意稀缺、损失机制的操控风险。'),
  src=source_links(('Yu-kai Chou / Octalysis ↗','https://yukaichou.com/gamification-examples/octalysis-complete-gamification-framework/')))

S(47,'METHODOLOGY','03','When NOT to gamify.',
  '<div class="cards three">'
  '<article><div class="eyebrow">DO / 支持真实目标</div><h3>尊重人</h3><p>尊重自主选择、可退出、可休息；反馈与健康价值一致。</p></article>'
  '<article><div class="eyebrow">DON\'T / 制造新负担</div><h3>不施压</h3><p>不以羞耻、惩罚、无尽签到或竞争推动健康行为。</p></article>'
  '<article><div class="eyebrow">TEST / 验证而非猜测</div><h3>看全面</h3><p>除了使用频率，还看用户感受、行为质量和潜在副作用。</p></article></div>'
  + takeaway('TAKEAWAY','好的游戏化可以让好的设计更有趣，但不能替代需求本身。'))

S(48,'EXTENSION','03','机制素材库 / 对照表',
  '<div class="cards three">'
  '<article><div class="eyebrow">Pokémon Sleep</div><h3>期待 / 收藏</h3><p>把等待转化为未知的新发现；睡眠 → 睡姿 → 图鉴。</p></article>'
  '<article><div class="eyebrow">Switch Sports</div><h3>动作映射 / 竞争</h3><p>身体即控制器；即时球路与旋转反馈 + 本地/在线对抗。</p></article>'
  '<article><div class="eyebrow">课堂脑暴</div><h3>六类机制</h3><p>收藏随机、养成陪伴、挑战成长、探索创造、叙事代入、协作社交。</p></article></div>'
  + takeaway('NOTE','Ring Fit Adventure 已移除——其核心论点「身体即控制器」已并入 P43–P44 的 Nintendo Switch Sports 案例。此页不新增完整案例，只作方法论后的精简参考。'),
  note='本页原为 Ring Fit Adventure 拓展，按讲者 2026-11-27 确认移除，改为机制素材库。')

# ---------- LEVEL 999 P49-P53 ----------
S(49,'CHAPTER','999','你被强化了，快上！',
  '<div class="split"><div><div class="eyebrow accent">LEVEL 999 / CREATE</div>'
  '<h2 class="question">把前面的知识，<br/>变成自己的项目<br/>开题与可验证原型。</h2></div>'
  '<div><div class="statement">999</div><p class="lead">知识库储备 → 开题 → 资源分享。<br/><br/>从一个具体的人与真实需求出发，而不是从传感器或游戏机制出发。</p></div></div>')

S(50,'RECAP','999','What / How / Why.',
  cards([('01 / DISCOVER','看懂设计','从案例提炼可迁移的设计策略。'),
         ('02 / BUILD','理解技术','任务—行为—特征—感知—反馈闭环。'),
         ('03 / ENGAGE','设计体验','找到行为阻力，再选择游戏机制。')])
  + takeaway('DESIGN TAKEAWAY','不从传感器或游戏机制出发，从一个具体的人与真实需求出发。'),
  note='三句话复习：为什么这样设计？我能不能做一个简化版？做完怎么验证有没有用？')

S(51,'DESIGN OPPORTUNITY','999','Make it your own.',
  '<div class="chain"><div><span>01</span><strong>用户 × 场景 × 需求</strong><small>一个具体的人</small></div>'
  '<div><span>02</span><strong>行为目标</strong><small>可观察、可测量</small></div>'
  '<div><span>03</span><strong>技术与体验</strong><small>感知—计算—反馈 / 机制</small></div>'
  '<div><span>04</span><strong>最小原型</strong><small>可验证的假设</small></div></div>'
  + '<div class="workgrid" style="margin-top:18px">'
  '<div><div class="eyebrow">CONTEXT</div><h3>健康场景</h3><textarea data-store="oppo0" placeholder="谁 / 何时 / 什么需求 例如：____________"></textarea></div>'
  '<div><div class="eyebrow">TECHNOLOGY</div><h3>技术媒介</h3><textarea data-store="oppo1" placeholder="感知什么 / 如何反馈 例如：____________"></textarea></div>'
  '<div><div class="eyebrow">MECHANISM</div><h3>体验策略</h3><textarea data-store="oppo2" placeholder="用什么机制支持行为 例如：____________"></textarea></div></div>'
  + '<div class="actions"><button data-copy="oppo">复制草案</button><button data-clear="oppo">清空草案</button><span>产出一个可验证的设计假设</span></div>',
  note='公式：用户 × 场景 × 需求 → 行为目标 → 技术与体验 → 最小原型。支持复制/清空草案（本地存储）。')

S(52,'RESOURCE LIBRARY','999','Your toolkit.',
  '<div class="cards four">'
  '<article><div class="eyebrow">RESEARCH</div><h3>案例与论文</h3><p>ACM Digital Library · MEI Lab · 作者项目页</p></article>'
  '<article><div class="eyebrow">PROTOTYPE</div><h3>硬件与仿真</h3><p>Wokwi · Tinkercad Circuits</p></article>'
  '<article><div class="eyebrow">CREATIVE CODING</div><h3>视觉与交互</h3><p>MediaPipe · p5.js · TouchDesigner</p></article>'
  '<article><div class="eyebrow">SERVICE DESIGN</div><h3>开题与验证</h3><p>用户访谈 · 服务蓝图 · 快速原型 · 可用性测试 · 反思</p></article></div>'
  + takeaway('NOTE','所有案例页保留原始资料链接；外部资源需要网络，两个本地词典入口断网可用。'))

S(53,'CLOSING','999','保持联系',
  '<div class="cover-main"><div class="eyebrow">THANK YOU / Q&amp;A</div>'
  '<div class="contacthero">保持联系<span>.</span></div>'
  '<p class="lead">黎铭晞 / Leonardo Li · 欢迎交流、分享与共同创作</p>'
  '<div class="contactgrid">'
  '<article><img alt="个人网站 · Leonardo Li" src="'+AVATAR+'"/>'
  '<div><h3>个人网站 · Portfolio 2026</h3><p><a href="https://leonardolee351-lmx.github.io/Leonardo_Portfolio_2026/index.html" target="_blank" rel="noopener">leonardolee351-lmx.github.io ↗</a></p></div></article>'
  '<article><img alt="小红书二维码" src="'+A+'qr/xiaohongshu.jpg"/>'
  '<div><h3>小红书 · Leonardo Li</h3><p>小红书号 310709340<br/><a href="https://www.xiaohongshu.com/user/profile/5f16628e000000000100061f" target="_blank" rel="noopener">主页 ↗</a></p></div></article>'
  '<article><img alt="个人微信二维码" src="'+A+'qr/wechat.jpg"/>'
  '<div><h3>个人微信 · Leonardo Li</h3><p>中国香港 九龙城区<br/>扫码添加交流</p></div></article></div>'
  '<p class="small">Email · leonardolee351@gmail.com · GitHub · leonardolee351-lmx</p></div>',
  note='讲者 2026-11-27 确认：个人网站 351 URL；小红书号 310709340；微信与小红书二维码已保存到 assets/qr/，本地可见。未确认的社交账号不要新增。',
  dark=True,
  src=source_links(('个人网站 ↗','https://leonardolee351-lmx.github.io/Leonardo_Portfolio_2026/index.html'),('About ↗','https://leonardolee351-lmx.github.io/Leonardo_Portfolio_2026/about.html')))

# === PAGES_PLACEHOLDER ===

# ============================================================ ASSEMBLE
BODY = '\n'.join(PAGES)
# remove v1.1 dictionary file-picker script (elements replaced by local links), keep rest
TAIL2 = TAIL
TAIL2 = re.sub(r"let dictUrl;const dict=document\.getElementById\('dictfile'\).*?openDict\.onclick=\(\)=>\{if\(dictUrl\)window\.open\(dictUrl,'_blank','noopener'\)\};", "", TAIL2)
TAIL2 = TAIL2.replace('Lecture V1.1', 'Lecture V1.2') if 'Lecture V1.1' in TAIL2 else TAIL2
EXTRA_CSS = (
    '<style>.dictlink{padding:12px 18px;background:var(--acid);border:0;color:#181d18;'
    'font-size:17px;font-weight:750;text-decoration:none;white-space:nowrap}'
    '.dictlink:hover{text-decoration:underline}'
    '.iot-wrap{background:#e8ebe1;padding:10px 16px;border:1px solid var(--line)}'
    '.iot-wrap .photo img{height:190px;background:#f3f4ed}'
    '.iot-wrap figcaption{text-align:center;font-size:14px;color:var(--muted)}'
    '.visualstack{margin-top:0}</style>'
)
OUT = HEAD.replace('Lecture V1.1', 'Lecture V1.2') + '\n' + EXTRA_CSS + '\n' + BODY + '\n' + TAIL2
(ROOT / 'Health_by_Design_Lecture_v1_2.html').write_text(OUT, encoding='utf-8')
print('written', len(PAGES), 'slides,', len(OUT), 'chars')
missing = [p for p in re.findall(r'src="(assets/[^"]+)"', OUT) if not (ROOT / p).exists()]
print('missing local images:', missing)
