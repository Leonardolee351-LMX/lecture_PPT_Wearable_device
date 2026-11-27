# -*- coding: utf-8 -*-
"""v1.7: hierarchical table of contents (major chapters -> subchapters)."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
SRC = ROOT / 'Health_by_Design_Lecture_v1_6.html'
DST = ROOT / 'Health_by_Design_Lecture_v1_7.html'
s = SRC.read_text(encoding='utf-8')

# ---------------------------------------------------------------------------
# 1. Replace the flat TOC slide with a hierarchical TOC
# ---------------------------------------------------------------------------
toc_re = re.compile(r'<section class="slide" data-kind="目录".*?</section>', re.S)
old = toc_re.search(s)
if not old:
    raise SystemExit('TOC slide not found')

subs = {
    '01': [
        ('章节导览', 4, 4), ('场景与价值地图', 5, 6),
        ('Lingo · 身体数据感知', 7, 9), ('Muse 2 · 感官反馈与调节', 10, 12),
        ('Sword Health / Move · 持续服务', 13, 15),
        ('ChewBit · 虚拟进食体验', 16, 17), ('师门拓展 · 可穿戴艺术', 18, 18),
        ('案例鉴赏方法论', 19, 20),
    ],
    '02': [
        ('章节导览', 21, 21), ('身体信号与 Vision Pro', 22, 24),
        ('Oura Ring 4 · 信号到意义', 25, 26), ('共创工作坊', 27, 28),
        ('词典 / IoT 信息链', 29, 32), ('师门拓展 / 休息', 33, 34),
    ],
    '03': [
        ('章节导览', 35, 35), ('游戏动机与机制概念', 36, 40),
        ('Pokémon Sleep · 期待设计', 41, 42),
        ('Switch Sports · 动作即输入', 43, 44),
        ('机制迁移方法论与素材库', 45, 48),
    ],
    '999': [
        ('章节导览', 49, 49), ('回顾 What / How / Why', 50, 50),
        ('设计机会 Make it your own', 51, 51), ('资源库 Your toolkit', 52, 52),
        ('保持联系', 53, 53),
    ],
}
chapter_titles = {
    '01': '挖掘身边的健康场景',
    '02': '可穿戴设备中的人机交互',
    '03': '可迁移的游戏化机制',
    '999': '你被强化了，快上！',
}


def pg(n):
    return '%02d' % n


def toc_sub_buttons(items):
    out = []
    for title, a, b in items:
        label = title if a == b else '%s <i>P%s–%s</i>' % (title, pg(a), pg(b))
        out.append('<button type="button" data-go="%d">%s</button>' % (a, label))
    return ''.join(out)


chapters = []
for key in ['01', '02', '03', '999']:
    items = subs[key]
    chapters.append(
        '<article class="toc-chapter" data-chapter="%s">'
        '<header><b>%s</b><h2>%s</h2><small>P%s–P%s</small></header>'
        '<div class="toc-subs">%s</div></article>'
        % (key, key, chapter_titles[key], pg(items[0][1]), pg(items[-1][2]), toc_sub_buttons(items))
    )

new_toc = (
    '<section class="slide" data-kind="目录" data-level="00" '
    'data-note="目录按大章节与小章节分层；点击小章节直接跳转。" data-title="目录">'
    '<div class="top"><div class="brand"><i class="mark"></i> HEALTH BY DESIGN / LEVEL 00</div>'
    '<div class="kind">目录</div></div>'
    '<div class="heading"><h1>目录</h1><p class="toc-hint">大章节 / 小章节 · 点击小章节跳转</p></div>'
    '<div class="content"><div class="toc-hierarchy">'
    '<div class="toc-intro"><b>00</b><span>开场与导入</span><small>P01–P03</small></div>'
    '<div class="toc-columns">%s</div></div></div>'
    '<div class="footer"><div class="source">ART × TECHNOLOGY / HEALTHCARE INTELLIGENCE</div>'
    '<div class="num">03 / 53</div></div></section>'
) % ''.join(chapters)
s = s[:old.start()] + new_toc + s[old.end():]

# ---------------------------------------------------------------------------
# 2. Replace the flat overview grid with grouped navigation
# ---------------------------------------------------------------------------
old_panel = '<aside id="overview"><header><h2>目录 / 页面导航</h2><button id="closeIndex">关闭 Esc</button></header><div class="indexgrid"></div></aside>'
new_panel = '<aside id="overview"><header><h2>目录 / 页面导航</h2><button id="closeIndex">关闭 Esc</button></header><div class="indexroot"></div></aside>'
if old_panel not in s:
    raise SystemExit('overview panel not found')
s = s.replace(old_panel, new_panel, 1)

old_js = "const grid=document.querySelector('.indexgrid');slides.forEach((s,i)=>{let b=document.createElement('button');let meta=document.createElement('b');meta.textContent=`${String(i+1).padStart(2,'0')} / LEVEL ${s.dataset.level} / ${s.dataset.kind}`;b.append(meta,document.createTextNode(s.dataset.title));b.onclick=()=>go(i);grid.append(b)});"
if old_js not in s:
    raise SystemExit('overview JS not found')

def js_group(level, title, items):
    entries = ','.join("['%s',%d,%d]" % (t.replace("'", "\\'"), a, b) for t, a, b in items)
    return "['%s','%s',[%s]]" % (level, title, entries)

nav_groups = "[['00','开场与导入',[['开场与导入',1,3]]]," + ','.join(
    js_group(k, chapter_titles[k], subs[k]) for k in ['01', '02', '03', '999']
) + ']'

new_js = r'''
const NAV_GROUPS=%s;
const navRoot=document.querySelector('.indexroot');
NAV_GROUPS.forEach(g=>{
  const sec=document.createElement('section');sec.className='nav-chapter';
  const hd=document.createElement('header');
  const lv=document.createElement('b');lv.textContent=g[0];
  const ttl=document.createElement('h3');ttl.textContent=g[1];
  hd.append(lv,ttl);sec.append(hd);
  g[2].forEach(sub=>{
    const box=document.createElement('div');box.className='nav-sub';
    const sh=document.createElement('button');sh.className='nav-sub-title';
    sh.textContent=sub[0]+'  ·  P'+String(sub[1]).padStart(2,'0')+(sub[2]>sub[1]?'–'+String(sub[2]).padStart(2,'0'):'');
    sh.onclick=()=>go(sub[1]-1);box.append(sh);
    const pages=document.createElement('div');pages.className='nav-pages';
    for(let p=sub[1];p<=sub[2];p++){
      const pb=document.createElement('button');pb.className='nav-page';
      pb.textContent=String(p).padStart(2,'0')+' '+slides[p-1].dataset.title;
      pb.onclick=()=>go(p-1);pages.append(pb);
    }
    box.append(pages);sec.append(box);
  });
  navRoot.append(sec);
});
document.querySelectorAll('.slide[data-kind="目录"] [data-go]').forEach(b=>b.onclick=()=>go(Number(b.dataset.go)-1));
''' % nav_groups
s = s.replace(old_js, new_js, 1)

# ---------------------------------------------------------------------------
# 3. Inject hierarchical TOC styles
# ---------------------------------------------------------------------------
css = '''
<style id="v17-hierarchical-toc">
/* ---------- on-slide table of contents: major -> minor ---------- */
.slide[data-kind="目录"] .heading{display:flex;align-items:baseline;justify-content:space-between;gap:20px}
.slide[data-kind="目录"] .heading h1{font-size:58px;line-height:1}
.slide[data-kind="目录"] .toc-hint{font-size:14px;color:var(--fg-muted);letter-spacing:.04em}
.slide[data-kind="目录"] .content{justify-content:flex-start;gap:12px}
.toc-hierarchy{display:flex;flex:1;flex-direction:column;gap:12px;width:100%;min-height:0}
.toc-intro{display:flex;align-items:center;gap:12px;border-left:4px solid var(--accent-on-light);padding:7px 14px;background:var(--surface)}
.toc-intro b{font-size:28px;line-height:1;color:var(--accent-on-light)}
.toc-intro span{font-size:18px;font-weight:700}
.toc-intro small{margin-left:auto;font-size:12px;color:var(--fg-muted)}
.toc-columns{display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:12px;flex:1;min-height:0}
.toc-chapter{
  display:flex;flex-direction:column;gap:9px;min-height:0;padding:14px 16px;
  background:var(--surface);border-left:4px solid var(--accent-on-light);
  box-shadow:0 6px 18px rgba(24,32,22,.06);
}
.toc-chapter header{display:flex;align-items:baseline;gap:10px;border-bottom:1px solid var(--hairline);padding-bottom:8px}
.toc-chapter header b{font-size:32px;line-height:1;color:var(--accent-on-light);font-family:var(--p-font-head)}
.toc-chapter header h2{font-size:20px;line-height:1.2;flex:1;min-width:0}
.toc-chapter header small{font-size:12px;color:var(--fg-muted);white-space:nowrap}
.toc-subs{display:grid;grid-template-columns:1fr 1fr;gap:5px 14px;align-content:center;min-height:0}
.toc-subs button{
  display:flex;align-items:baseline;justify-content:space-between;gap:6px;
  border:0;border-left:2px solid var(--hairline);background:transparent;color:var(--fg);
  font:inherit;font-size:13.5px;line-height:1.25;text-align:left;padding:5px 7px;cursor:pointer;
}
.toc-subs button:hover{background:var(--surface-2);border-left-color:var(--accent-on-light)}
.toc-subs button i{font-style:normal;font-size:11px;color:var(--fg-muted);white-space:nowrap}
/* ---------- G-key panel: same hierarchy, scrollable ---------- */
#overview{background:#111812}
#overview .indexroot{max-width:1380px;margin:0 auto;display:flex;flex-direction:column;gap:18px}
#overview .nav-chapter{border-left:4px solid var(--p-acid);padding:4px 0 4px 18px}
#overview .nav-chapter>header{display:flex;justify-content:flex-start;align-items:baseline;gap:14px;margin-bottom:10px}
#overview .nav-chapter>header b{font-size:34px;color:var(--p-acid);font-family:var(--p-font-head)}
#overview .nav-chapter>header h3{font-size:22px;margin:0}
#overview .nav-sub{margin:8px 0 12px}
#overview .nav-sub-title{
  background:transparent;border:0;border-bottom:1px solid #48574a;color:#fff;
  font:inherit;font-size:15px;font-weight:700;padding:4px 0;cursor:pointer;text-align:left;
}
#overview .nav-sub-title:hover{color:var(--p-acid)}
#overview .nav-pages{display:flex;flex-wrap:wrap;gap:6px;margin-top:7px}
#overview .nav-page{
  background:#263128;border:1px solid #48574a;color:#d7e0d4;border-radius:2px;
  font:inherit;font-size:11px;padding:5px 7px;cursor:pointer;max-width:270px;
  overflow:hidden;text-overflow:ellipsis;white-space:nowrap;
}
#overview .nav-page:hover{background:var(--p-acid);color:#182019;border-color:var(--p-acid)}
@media print{
  .toc-subs button{cursor:default}
}
</style>
'''
if '</head>' not in s:
    raise SystemExit('no head')
s = s.replace('</head>', css + '</head>', 1)
DST.write_text(s, encoding='utf-8')
print('wrote', DST.name, len(s), 'chars; TOC chapters:', len(chapters))
