# -*- coding: utf-8 -*-
"""V1.13 — baseline V1.12. Adds: Sword Health official multi-product imagery,
annotated Apple Vision Pro sensor maps, text+icon P39, Octalysis framework chart,
Pokemon Sleep UI consolidated into a dedicated new page (53 -> 54 slides)."""
import re, os, json, collections

# ============================================================ 0. annotated VP sensor diagrams
from PIL import Image, ImageDraw, ImageFont
FONTS = ['C:/Windows/Fonts/msyh.ttc', 'C:/Windows/Fonts/msyhbd.ttc',
         'C:/Windows/Fonts/simhei.ttf', 'C:/Windows/Fonts/simsun.ttc']
FP = next((f for f in FONTS if os.path.exists(f)), None)
def F(sz):
    return ImageFont.truetype(FP, sz) if FP else ImageFont.load_default()

INK=(24,29,24); PAPER=(243,244,237); SURF=(233,236,227); ACID=(216,250,87)
DEEP=(79,99,0); MUTED=(92,102,91); LINE=(203,208,196)

def diagram(out, base, title, subtitle, items, dots, summary, footnote):
    W,H=1600,900
    c=Image.new('RGB',(W,H),PAPER); d=ImageDraw.Draw(c)
    d.rectangle([0,0,W,96],fill=INK)
    d.text((48,20),title,font=F(34),fill=(248,249,241))
    d.text((48,64),subtitle,font=F(16),fill=(189,201,184))
    d.text((W-360,36),'APPLE 官方实拍  +  教学标注',font=F(17),fill=ACID)
    # photo panel
    bx,by,bw,bh=44,116,950,610
    d.rectangle([bx,by,bx+bw,by+bh],fill=(12,15,13))
    im=Image.open(base).convert('RGB')
    r=min(bw/im.width,bh/im.height)
    iw,ih=int(im.width*r),int(im.height*r)
    im=im.resize((iw,ih),Image.LANCZOS)
    px,py=bx+(bw-iw)//2,by+(bh-ih)//2
    c.paste(im,(px,py))
    for i,(rx,ry) in enumerate(dots,1):
        x,y=px+int(iw*rx),py+int(ih*ry)
        d.ellipse([x-19,y-19,x+19,y+19],fill=ACID,outline=INK,width=2)
        d.text((x-7,y-12),str(i),font=F(19),fill=INK)
    # legend panel
    lx,ly,lw=1020,116,536
    d.rectangle([lx,ly,lx+lw,by+bh],fill=SURF)
    for i,(zh,en) in enumerate(items,1):
        y=ly+18+(i-1)*97
        d.ellipse([lx+18,y+2,lx+50,y+34],fill=DEEP)
        d.text((lx+27,y+7),str(i),font=F(17),fill=(248,249,241))
        d.text((lx+64,y),zh,font=F(21),fill=INK)
        d.text((lx+64,y+32),en,font=F(14),fill=MUTED)
        if i<len(items): d.line([lx+18,y+78,lx+lw-18,y+78],fill=LINE,width=1)
    # summary + footnote
    d.rectangle([44,748,W-44,838],fill=ACID)
    d.text((64,766),summary,font=F(23),fill=INK)
    d.text((48,858),footnote,font=F(14),fill=MUTED)
    c.save(out,'JPEG',quality=90,optimize=True)
    print('diagram',out,c.size)

diagram('assets/diagrams/VP-sensors-external-annotated.jpg',
    'assets/cases/visionpro/VisionPro-sensors-all.jpg',
    'Apple Vision Pro · 外部传感器分布 / EXTERNAL SENSOR MAP',
    '按位置拆解：谁在看见世界、谁在测量深度、谁在追踪身体',
    [('2× RGB 主摄','VST 透视 / 前向拍摄与空间视频'),
     ('4× 侧前鱼眼红外','6DoF 头部追踪 / 环境定位'),
     ('2× 下视红外 + 红外照明','躯干、腿部与桌面手势'),
     ('LiDAR dToF 扫描仪','空间深度感知与三维重建'),
     ('TrueDepth 结构光','面部扫描 / 精细前向手势'),
     ('6× MEMS 麦克风','语音输入与空间音频采集')],
    [(0.20,0.50),(0.34,0.36),(0.66,0.36),(0.80,0.50),(0.50,0.24),(0.50,0.72)],
    '12 摄像头  +  5 传感器  +  6 麦克风   →   R1 芯片统一融合，交付给 M2 渲染',
    '教学示意标注 · 底图为 Apple 官方产品图；传感器数量与命名以 Apple 官方技术规格为准。')

diagram('assets/diagrams/VP-sensors-inside-annotated.jpg',
    'assets/optimized/v18_vp_eye.jpg',
    'Apple Vision Pro · 内侧传感与交互链路 / INSIDE & INPUT CHAIN',
    '从「看见眼睛」到「确认意图」：无手柄自然交互如何成立',
    [('4× 内侧红外眼动摄像头','捕捉注视方向与眼球运动'),
     ('LED 红外光环','低光下为眼动追踪持续补光'),
     ('Optic ID 虹膜识别','解锁 / 身份与个性化校准'),
     ('注视 = 目标选择','眼动定位意图对象，无需手柄'),
     ('捏合 = 确认操作','下视摄像头识别手指动作'),
     ('R1 低延迟融合','摄像头与传感器数据实时同步')],
    [(0.29,0.46),(0.71,0.46),(0.50,0.26),(0.50,0.70),(0.16,0.62),(0.84,0.62)],
    '眼动定位意图  +  手势确认  +  语音补充   →   手 / 眼 / 口协同的自然交互',
    '教学示意标注 · 底图为 Apple 官方产品图；交互链路为课堂归纳，不等于 Apple 官方技术文档。')

# ============================================================ 1. load + remap 53 -> 54
BASE='Health_by_Design_Lecture_v1_12.html'; OUT='Health_by_Design_Lecture_v1_13.html'
html=open(BASE,encoding='utf-8').read()
parts=re.split(r'(?=<section class="slide)',html)
head,S=parts[0],parts[1:]
assert len(S)==53,len(S)
def R(n): return n if n<=42 else n+1
def remap_text(t):
    t=re.sub(r'(class="num">)(\d+)( / )53',lambda m:m.group(1)+str(R(int(m.group(2))))+m.group(3)+'54',t)
    t=re.sub(r'data-go="(\d+)"',lambda m:'data-go="%d"'%R(int(m.group(1))),t)
    t=re.sub(r"\['([^']+)',(\d+),(\d+)\]",lambda m:"['%s',%d,%d]"%(m.group(1),R(int(m.group(2))),R(int(m.group(3)))),t)
    t=re.sub(r'P(\d+)[–-](\d+)',lambda m:'P%d–P%d'%(R(int(m.group(1))),R(int(m.group(2)))),t)
    return t
S=[remap_text(s) for s in S]
# fix Pokemon Sleep ranges so they cover the new page 43
for i,s in enumerate(S):
    s=s.replace('Pokémon Sleep · 期待设计 <i>P41–P42</i>','Pokémon Sleep · 期待设计 <i>P41–P43</i>')
    s=s.replace('<i>P41–P42</i>','<i>P41–P43</i>')
    s=s.replace("['Pokémon Sleep · 期待设计',41,42]","['Pokémon Sleep · 期待设计',41,43]")
    S[i]=s

# ============================================================ 2. insert new page at position 43
NEW='''<section class="slide" data-kind="CASE DECONSTRUCTION" data-level="03" data-note="官方 App Store 交互界面补充：睡眠阶段数据详情与每周节律总结，用于说明「持续投入」的数据反馈与奖励闭环；均为官方素材，机制归纳为课堂观点。" data-title="Pokémon Sleep · 数据与周节律"><div class="top"><div class="brand"><i class="mark"></i> HEALTH BY DESIGN / LV.3</div><div class="kind">CASE DECONSTRUCTION</div></div><div class="heading"><h1>Pokémon Sleep · 数据与周节律</h1><p class="subtitle">官方交互界面 05–06 · 从每日记录到每周反馈</p></div><div class="content"><div class="wide-split"><div class="wide-left"><article class="detail"><div class="eyebrow">05 / DAILY DETAIL</div><h3>睡眠阶段数据详情</h3><p>把一次睡眠拆成打盹 / 浅睡 / 深睡等阶段与占比，让「昨晚睡得怎样」变成可回看的具体结构，而不是一个模糊感受。</p></article><article class="detail"><div class="eyebrow">06 / WEEKLY RHYTHM</div><h3>每周节律与奖励</h3><p>以一周为尺度汇总睡眠分数、时长与奖励，形成「持续投入 → 看见累计变化」的长期反馈环。</p></article><article class="detail"><div class="eyebrow">DESIGN READ</div><h3>设计解读</h3><p>界面不新增任务，只把已经发生的日常行为重新组织成可被期待、可被回顾的证据。</p></article><div class="takeaway"><b>BOUNDARY</b><span>机制归纳属课堂分析；真实界面均为官方素材。避免把睡眠分数做成排名或焦虑来源。</span></div></div><div class="v112-duo"><figure><img src="assets/cases/pokemon_sleep/PokemonSleep-appstore-07.png" alt="官方 UI 05 · 睡眠阶段数据详情" loading="eager"/><figcaption>官方 UI 05 · 睡眠阶段数据详情</figcaption></figure><figure><img src="assets/cases/pokemon_sleep/PokemonSleep-appstore-08.png" alt="官方 UI 06 · 每周睡眠节律与奖励" loading="eager"/><figcaption>官方 UI 06 · 每周睡眠节律与奖励</figcaption></figure></div></div></div><div class="footer"><div class="source"><a href="https://www.pokemonsleep.net/en/" target="_blank" rel="noopener">Pokémon Sleep 官方 ↗</a></div><div class="num">43 / 54</div></div></section>'''
S.insert(42,NEW)
assert len(S)==54,len(S)

def page(n): return S[n-1]
def setpage(n,s): S[n-1]=s
def rep(n,old,new,cnt=1):
    s=page(n); assert old in s,'P%d missing: %s'%(n,old[:80]); setpage(n,s.replace(old,new,cnt))
def swapfig(n,src,new):
    s=page(n); ms=[m for m in re.finditer(r'<figure\b[^>]*>.*?</figure>',s,re.S) if src in m.group(0)]
    assert len(ms)==1,(n,src,len(ms))
    m=ms[0]; setpage(n,s[:m.start()]+new+s[m.end():])

POKE='https://www.pokemonsleep.net/en/'
SWORD='https://swordhealth.com/'
APPLE='https://www.apple.com/apple-vision-pro/specs/'
OCT='https://yukaichou.com/gamification-examples/octalysis-complete-gamification-framework/'

# ============================================================ 3. P39 : pure text + logo icons
ICONS=[
 '<path d="M12 2l2.9 6.3 6.9.8-5.1 4.7 1.4 6.8L12 17.3 5.9 20.6l1.4-6.8L2.2 9.1l6.9-.8z"/>',
 '<path d="M12 21S4 16.1 4 10.6A4.6 4.6 0 0 1 12 7a4.6 4.6 0 0 1 8 3.6C20 16.1 12 21 12 21z"/>',
 '<path d="M5 20V5m0 1h11l-2 4 2 4H5"/><path d="M17 20h3"/>',
 '<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>',
 '<path d="M4 4h7a3 3 0 0 1 3 3v13a3 3 0 0 0-3-3H4zM20 4h-3a3 3 0 0 0-3 3v13a3 3 0 0 1 3-3h3z"/>',
 '<circle cx="12" cy="6" r="2.6"/><circle cx="5" cy="17" r="2.6"/><circle cx="19" cy="17" r="2.6"/><path d="M10.6 8.3L6.5 14.7M13.4 8.3l4 6.4M7.6 17h8.8"/>',
]
NAMES=[('收藏 / 随机','好奇、期待、发现'),('养成 / 陪伴','情感联结、照顾'),
       ('挑战 / 成长','能力感、逐步掌握'),('探索 / 创造','自主、表达、发现'),
       ('叙事 / 代入','使命感、身份、意义'),('协作 / 社交','归属、共同目标')]
def svg(p): return '<svg class="v113-ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+p+'</svg>'
cards=''.join('<article>%s<div class="eyebrow">%02d / MECHANISM</div><h3>%s</h3><p>%s</p></article>'
              % (svg(ICONS[i]),i+1,t[0],t[1]) for i,t in enumerate(NAMES))
s=page(39)
c=re.search(r'(<div class="content">)(.*?)(<div class="footer">)',s,re.S)
assert c
newcontent='<div class="content"><div class="v113-mech">'+cards+'</div><div class="takeaway"><b>TAKEAWAY</b><span>先归纳，后给理论：游戏机制 → 人类动机 → 体验设计策略。积分、徽章、排行榜只是表现形式，不是所有体验的答案。</span></div></div>'
setpage(39,s[:c.start()]+newcontent+s[c.end(2):])
rep(39,'<div class="source"><a href="%s" target="_blank" rel="noopener">Pokémon Sleep 官方 ↗</a></div>'%POKE,
       '<div class="source">ART × TECHNOLOGY / HEALTHCARE INTELLIGENCE</div>')

# ============================================================ 4. P49 (was P48) : Octalysis framework chart
rep(49,'<div class="heading"><h1>机制素材库 / 对照表</h1></div>',
       '<div class="heading"><h1>机制素材库 / 对照表</h1><p class="subtitle">八角行为分析框架 / Octalysis Framework · 八大核心驱动力速查</p></div>')
s=page(49)
k=s.find('<div class="v112-duo">')
e=s.find('<div class="footer">',k)
assert k>0 and e>k,'P49 duo not found'
OCTFIG='<figure class="v113-oct" data-v113-zoom="octalysis"><img src="assets/diagrams/octalysis-framework.jpg" alt="八角行为分析框架 / Octalysis Framework" loading="eager"/><figcaption>八角行为分析框架 · 点击图片放大阅读 ↗</figcaption></figure>'
setpage(49,s[:k]+OCTFIG+'</div></div>'+s[e:])
rep(49,'<div class="source"><a href="%s" target="_blank" rel="noopener">Pokémon Sleep 官方 ↗</a></div>'%POKE,
       '<div class="source"><a href="%s" target="_blank" rel="noopener">Yu-kai Chou / Octalysis ↗</a></div>'%OCT)
rep(49,'此页不新增完整案例，只作方法论后的精简参考。','此页以八角框架作机制速查对照表，不新增完整案例。')

# ============================================================ 5. Sword Health : official multi-product imagery + system story
SW='assets/cases/sword_health/'
rep(6,'assets/optimized/v18_sword_band.jpg',SW+'opt_00.jpg')
rep(6,'alt="Sword Health 体系 · 官方设备与 App"','alt="Sword Health Move · 官方可穿戴腕带与活动界面"')
rep(13,'assets/cases/sword_move/sword_move_band_with_sword_app_interface_showing_move_program_and_exercises_png_8a76e10892.png',SW+'opt_15.jpg')
rep(13,'alt="Sword Health 体系官方穿戴设备与 App 界面"','alt="Sword Health 官方场景 · 居家运动与设备/App 实时反馈"')
rep(13,'<figcaption>Sword 官方图','<figcaption>Sword Health 官方场景 · 居家运动与实时反馈')
rep(13,'用方买「能跳起来追着孩子跑」，买方买 3.3x ROI——同一产品，两层买单逻辑。',
       '同一产品两层买单逻辑；且它并非单品，而是覆盖肌骨、女性健康、运动、风险预测与代谢的分层服务体系。')
rep(14,'assets/cases/sword_move/sword_app_move_weekly_plan_77a4ed9fe3.png',SW+'opt_04.jpg')
rep(14,'alt="Sword Health App · 每周训练计划界面"','alt="Sword Health Move · 官方三屏 App 交互界面"')
rep(14,'<figcaption>Sword Health App · 每周训练计划界面</figcaption>','<figcaption>Sword Health Move · 官方 App 界面组</figcaption>')
rep(14,'assets/cases/sword_move/sword_app_move_pairing_tracker_47648397ef.png',SW+'opt_17.jpg')
rep(14,'alt="Sword Health App · 治疗师配对与进度界面"','alt="Sword Health App · 界面与 24/7 真人专家支持"')
rep(14,'<figcaption>Sword Health App · 治疗师配对与进度界面</figcaption>','<figcaption>Sword Health App · 24/7 真人专家支持</figcaption>')
rep(14,'用户与专业人员双角色、服务触点与反馈闭环——讲成软件 + 服务，不要讲成单独的智能手表。',
       '<b>体系：</b>Thrive（肌骨）/ Bloom（女性健康）/ Move（运动习惯）/ Predict（风险识别）/ Pulse（代谢）/ Academy（教育）。不是单品，是按人群与风险分层的服务矩阵；用户与专业人员双角色构成反馈闭环。')
rep(15,'assets/optimized/v18_sword_path.jpg',SW+'opt_01.jpg')
rep(15,'alt="Sword 官方治疗路径服务图 · 官方图"','alt="Sword Health 官方 · 可穿戴设备、连接状态与 App 界面"')
rep(15,'<figcaption>Sword 官方治疗路径服务图 · 官方图</figcaption>','<figcaption>Sword Health 官方 · 设备连接与 App 数据界面</figcaption>')
for n in (13,14,15):
    setpage(n,page(n).replace('https://sword.com/solutions/move',SWORD))
setpage(3,page(3).replace('Sword Health 体系 · 持续服务','Sword Health 体系 · 持续服务'))
S[53]=S[53].replace('https://sword.com/solutions/move',SWORD)

# ============================================================ 6. Vision Pro : annotated sensor maps
rep(23,'assets/cases/visionpro/VisionPro-eye-tracking.jpg','assets/diagrams/VP-sensors-external-annotated.jpg')
rep(23,'class="photo"','class="photo v113-diagram"')
rep(23,'alt="Apple Vision Pro 眼动追踪官方图"','alt="Apple Vision Pro 外部传感器分布 · 官方实拍 + 教学标注"')
rep(23,'<figcaption>Apple 官方眼动追踪图','<figcaption>外部传感器分布标注图解')
rep(23,'<b>事实：</b>眼动摄像头与红外光源、外部摄像头与空间感知组件，配合计算处理，让注视和手势成为交互输入。',
       '<b>外部阵列：</b>2× RGB 主摄、4× 侧前鱼眼红外、2× 下视红外、LiDAR、TrueDepth 与 6 麦克风——12 摄像头 + 5 传感器由 R1 芯片融合。')
rep(23,'<p class="small">互补输入——眼动定位意图目标，手势确认操作。</p>',
       '<p class="small">右图为官方实拍 + 教学标注：按位置拆解各传感器职责；数量以 Apple 官方规格为准。</p>')
rep(24,'assets/cases/visionpro/VisionPro-hands.jpg','assets/diagrams/VP-sensors-inside-annotated.jpg')
rep(24,'class="wide-hero"','class="wide-hero v113-diagram"')
rep(24,'alt="Apple Vision Pro 手势官方图 · 官方图"','alt="Apple Vision Pro 内侧传感与交互链路 · 官方实拍 + 教学标注"')
rep(24,'<figcaption>Apple Vision Pro 手势官方图 · 官方图</figcaption>','<figcaption>内侧传感与交互链路标注图解</figcaption>')
rep(24,'<p>注视 / 捏合 → 眼动摄像头、红外光源、外部相机与空间感知。</p>',
       '<p>内侧 4× 红外眼动摄像头 + LED 环捕捉注视；Optic ID 识别身份；R1 低延迟融合全部输入。</p>')
rep(24,'<span>先定义任务与行为，再选择能够测量该行为的技术。</span>',
       '<span>先定义任务与行为，再选择能够测量该行为的技术。右图为内侧传感器与交互链路的教学标注图解。</span>')
for n in (22,23,24):
    setpage(n,page(n).replace(APPLE,APPLE))

# ============================================================ 7. clickable official links (new page numbering)
LINGO='https://www.hellolingo.com/'; MUSE='https://choosemuse.com/products/muse-2'
CHEW='https://neoluxqq.github.io/assets/pdf/ChewBit-20251215.pdf'; GER='https://www.sensoree.com/artifacts/ger-mood-sweater/'
OURA='https://ouraring.com/'; NIN='https://nintendoswitchsports.nintendo.com/'
PAGE_HREF={5:[LINGO,MUSE,OURA,APPLE],6:[LINGO,MUSE,SWORD,CHEW],
 7:LINGO,8:LINGO,9:LINGO,10:MUSE,11:MUSE,12:MUSE,13:SWORD,14:SWORD,15:SWORD,
 16:CHEW,17:CHEW,18:GER,22:APPLE,23:APPLE,24:APPLE,25:OURA,26:OURA,
 41:POKE,42:POKE,43:POKE,44:NIN,45:NIN,49:None}
def add_hrefs(sec,url):
    if url is None: return sec
    if isinstance(url,(list,tuple)):
        it=iter(url);last=url[-1]
        return re.sub(r'<figure\s+([^>]*?)>',lambda m:'<figure data-href="%s" %s>'%(next(it,last),m.group(1)),sec)
    return sec.replace('<figure ','<figure data-href="%s" '%url)
for n,u in PAGE_HREF.items(): setpage(n,add_hrefs(page(n),u))

# ============================================================ 8. CSS + JS
CSS=r'''
<style id="v113-system">
/* P39 : pure text + logo icons, no decorative photo */
.v113-mech{flex:1;min-height:0;display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(2,1fr);gap:16px}
.v113-mech article{display:flex;flex-direction:column;gap:8px;justify-content:center;min-height:0;padding:20px 26px;
  background:var(--surface);border-left:4px solid var(--accent-on-light)}
.v113-mech .eyebrow{font-size:11px;letter-spacing:.2em;color:var(--fg-muted);font-weight:800}
.v113-mech h3{font-size:27px;margin:0;line-height:1.16}
.v113-mech p{font-size:17px;margin:0;color:var(--fg-muted)}
.v113-ico{width:44px;height:44px;color:var(--accent-on-light);flex:none}
.slide[data-title="从游戏经验提取机制。"] .takeaway{margin:0}

/* Octalysis full framework chart + click-to-zoom */
.v113-oct{margin:0;min-height:0;height:100%;display:flex;flex-direction:column;gap:5px;
  border:1px solid var(--hairline);background:#fff;padding:8px;cursor:zoom-in}
.v113-oct img{flex:1;min-height:0;width:100%;height:100%;object-fit:contain;display:block}
.v113-oct figcaption{flex:none;font-size:11px;color:var(--fg-muted);text-align:center}
.v113-zoom{position:fixed;inset:0;z-index:99999;background:rgba(14,20,15,.94);display:flex;align-items:center;justify-content:center;padding:34px}
.v113-zoom[hidden]{display:none}
.v113-zoom img{max-width:100%;max-height:100%;object-fit:contain;box-shadow:0 24px 70px rgba(0,0,0,.55)}
.v113-zoom button{position:absolute;top:20px;right:26px;background:var(--p-acid);color:var(--p-ink);
  border:0;padding:10px 18px;font-weight:800;font-size:15px;cursor:pointer}

/* annotated VP diagrams must stay complete, never cropped */
figure.v113-diagram{display:flex;flex-direction:column;min-height:0;height:100%;margin:0;gap:6px}
figure.v113-diagram img{flex:1;min-height:0;width:100%;height:100%;object-fit:contain!important;background:var(--p-paper);display:block}
.slide[data-title="Apple Vision Pro."] .split.case{align-items:stretch;min-height:0}
.slide[data-title="Apple Vision Pro."] .split.case>div:last-child{min-height:0;height:100%;display:flex}
</style>
'''
ZOOM='''<div class="v113-zoom" id="v113-zoom-octalysis" hidden><button type="button" data-v113-close>关闭 ✕</button><img src="assets/diagrams/octalysis-framework.jpg" alt="八角行为分析框架 / Octalysis Framework"/></div>'''
JS=r'''<script>
/* V1.13 */
document.querySelectorAll('figure[data-href]').forEach(function(el){
  el.addEventListener('click',function(ev){
    if(ev.target.closest&&ev.target.closest('a'))return;
    window.open(el.getAttribute('data-href'),'_blank','noopener');
  });
});
(function(){
  var z=document.getElementById('v113-zoom-octalysis');
  document.querySelectorAll('[data-v113-zoom]').forEach(function(el){
    el.addEventListener('click',function(){if(z)z.hidden=false});
  });
  if(z)z.addEventListener('click',function(e){if(e.target!==z.querySelector('img'))z.hidden=true});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&z)z.hidden=true});
})();
</script>'''
assert '</head>' in head
head=head.replace('</head>',CSS+'</head>',1)
out=head+''.join(S)
assert '</body>' in out
out=out.replace('</body>',ZOOM+JS+'</body>',1)
open(OUT,'w',encoding='utf-8').write(out)

# ============================================================ 9. sanity
imgs=re.findall(r'<img[^>]*?src="([^"]+)"',out)
print('slides',out.count('<section class="slide'),'imgs',len(imgs))
print('broken',[p for p in imgs if p.startswith('assets/') and not os.path.exists(p)])
print('dupes',[(k,v) for k,v in collections.Counter(imgs).items() if v>1])
print('num54',out.count('/ 54'),'num53',out.count('/ 53'))
print('navGroupsPokemon',re.findall(r"\['Pokémon Sleep · 期待设计',\d+,\d+\]",out))
print('data-go 43/44/54',out.count('data-go="43"'),out.count('data-go="44"'),out.count('data-go="54"'))
print('octalysis',out.count('octalysis-framework'),'VP diagrams',out.count('VP-sensors-'))
print('sword new',out.count('sword_health/opt_'),'CO-EVO',out.count('CO-EVO'),'LV.3',out.count('LV.3'))
# cleanup downloaded probe files
import glob
for f in glob.glob('assets/cases/visionpro/_probe_*.jpg'):
    os.remove(f)
print('probes cleaned',len(glob.glob('assets/cases/visionpro/_probe_*.jpg')))
