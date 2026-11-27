# -*- coding: utf-8 -*-
"""Build V1.9 from V1.8: rebuild the P2 self-introduction slide.

Changes on P2 only:
  * replace the inline base64 portrait with the speaker's badge portrait
    (assets/optimized/v19_portrait.png), kept at full size, object-fit:contain
  * add 2 role/title cards (GAFA AI lab + HKSTP; 2025 graduate show prologue)
  * add 6 legible awards from the supplied resume screenshot
  * add the readable part of the "personal strengths" paragraph
  * drop the outdated note "不擅自增加身份与成就"
  * left image / right text split (never top-bottom), no page overflow

Re-runnable: always reads V1.8 and writes V1.9, never mutates V1.8.
"""
import re
import os

SRC = 'Health_by_Design_Lecture_v1_8.html'
DST = 'Health_by_Design_Lecture_v1_9.html'

NEW_P2 = '''<section class="slide" data-kind="INTRO" data-level="00" data-note="讲者 2026-11-27 提供：工牌肖像、奖项履历截图（assets/optimized/v19_awards_source.png）。奖项清单按截图可辨识文字重排；截图中一条被蓝色涂抹遮挡的奖项与「个人优势」句末被划线遮挡的一句均未编造、未收录。新增身份：GAFA AI 实验室联合创始人 / HKSTP Project Incubation；2025 研究生院毕业秀《序章》交互开发负责人。个人网站 URL 已由讲者再次确认。" data-title="黎铭晞 / Leonardo Li"><div class="top"><div class="brand"><i class="mark"></i> HEALTH BY DESIGN / LEVEL 00</div><div class="kind">INTRO</div></div><div class="heading"><h1>黎铭晞 / Leonardo Li</h1></div><div class="content"><div class="v19-intro"><figure class="v19-badge"><img src="assets/optimized/v19_portrait.png" alt="黎铭晞 / Leonardo Li 讲者肖像" loading="eager"/><figcaption>ID BADGE &nbsp;/&nbsp; LEONARDO LI</figcaption></figure><div class="v19-bio"><div class="eyebrow accent">HUMAN&ndash;COMPUTER INTERACTION &nbsp;/&nbsp; 人机交互</div><h2 class="v19-statement">跨越数字与物理世界，<br/>让想法变得可触摸。</h2><p class="v19-lead">曾从事数字媒体艺术与城市设计；现关注 Agent 机制（Alignment / Memory / Trust）、具身性体验（Digital &amp; Tangible）与快速原型。base 深圳与香港 &nbsp;·&nbsp; 小猫 &nbsp;·&nbsp; Citywalk &nbsp;·&nbsp; Archery &nbsp;·&nbsp; Vibe Coding。</p><div class="v19-titles"><article class="v19-title"><span class="v19-t-kicker">ROLE 01</span><b>GAFA AI 实验室 &nbsp;·&nbsp; 联合创始人</b><span>HKSTP &nbsp;·&nbsp; Project Incubation</span></article><article class="v19-title"><span class="v19-t-kicker">ROLE 02</span><b>2025 研究生院毕业秀《序章》</b><span>交互开发负责人</span></article></div><div class="v19-awards"><div class="v19-sec-label">SELECTED AWARDS &amp; HONORS &nbsp;/&nbsp; 奖项与履历</div><ul><li>IEEE PacificVis 2026 Shortlist</li><li>AI Agent 2025 toC 榜单 TOP 10% &nbsp;·&nbsp; 伯乐与千里马分榜 TOP 1</li><li>G-Cross 国际工业设计奖</li><li>「包豪斯」国际设计大赛 银奖</li><li>广东省环境艺术设计大赛 金奖</li><li>Xbot 科创夏令营「最佳用户洞察奖」（5 万启动资金）</li></ul></div><p class="v19-strength"><b>个人优势</b>　具备 AI 产品全链路设计能力，涵盖用户研究、需求拆解与交互落地；擅长 AI 工具链 TRAE &nbsp;·&nbsp; ComfyUI &nbsp;·&nbsp; TouchDesigner &nbsp;·&nbsp; LLM，完成从概念到前端实现的全流程，兼具实时交互影像开发与数据可视化叙事能力。</p></div></div></div><div class="footer"><div class="source"><a href="https://leonardolee351-lmx.github.io/Leonardo_Portfolio_2026/index.html" rel="noopener" target="_blank">个人网站 ↗ ↗</a> &nbsp;·&nbsp; <a href="https://leonardolee351-lmx.github.io/Leonardo_Portfolio_2026/about.html" rel="noopener" target="_blank">About ↗ ↗</a> &nbsp;·&nbsp; 履历与奖项由讲者提供</div><div class="num">02 / 53</div></div></section>'''

CSS = '''
<style id="v19-intro-bio">
/* P2 speaker bio: large left portrait, right-hand credentials. Left/right, never stacked. */
.v19-intro{flex:1;min-height:0;display:grid;grid-template-columns:.76fr 1.24fr;gap:34px;align-items:stretch}
.v19-badge{
  margin:0;min-height:0;height:100%;display:flex;flex-direction:column;gap:8px;
  border:1px solid var(--hairline);padding:12px;overflow:hidden;
  background:radial-gradient(ellipse 80% 58% at 50% 16%,var(--p-jade-050,#eef5ec) 0%,var(--surface) 78%);
  box-shadow:inset 0 0 0 6px rgba(255,255,255,.55),0 14px 32px rgba(24,32,22,.10);
}
.v19-badge img{flex:1;min-height:0;width:100%;height:100%;object-fit:contain;display:block;filter:drop-shadow(0 10px 18px rgba(24,32,22,.16))}
.v19-badge figcaption{flex:none;font-size:12px;letter-spacing:.18em;font-weight:800;color:var(--muted);text-align:center}
.v19-bio{min-height:0;display:flex;flex-direction:column;gap:12px;justify-content:center}
.v19-statement{font-size:41px;line-height:1.16;letter-spacing:-.02em;margin:0}
.v19-lead{font-size:17px;line-height:1.55;color:var(--muted);margin:0}
.v19-titles{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.v19-title{
  display:flex;flex-direction:column;gap:3px;min-width:0;padding:9px 13px;
  border-left:4px solid var(--accent-on-light,var(--accent));
  background:linear-gradient(95deg,var(--p-jade-050,#eef5ec),var(--surface) 86%);
}
.v19-title .v19-t-kicker{font-size:11px;letter-spacing:.16em;font-weight:800;color:var(--muted)}
.v19-title b{font-size:17px;line-height:1.3}
.v19-title span:last-child{font-size:14px;color:var(--muted)}
.v19-awards{min-width:0}
.v19-sec-label{font-size:12px;letter-spacing:.14em;font-weight:800;color:var(--accent-on-light,var(--accent));margin-bottom:7px;border-bottom:1px solid var(--line);padding-bottom:5px}
.v19-awards ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:6px 18px}
.v19-awards li{font-size:15px;line-height:1.35;padding-left:14px;position:relative;min-width:0}
.v19-awards li::before{content:"";position:absolute;left:0;top:.52em;width:6px;height:6px;border-radius:50%;background:var(--accent-on-light,var(--accent))}
.v19-strength{font-size:13px;line-height:1.5;color:var(--muted);margin:0;border-top:1px dashed var(--line);padding-top:8px}
.v19-strength b{color:var(--fg);letter-spacing:.1em}
</style>
'''


def main():
    src = open(SRC, encoding='utf-8').read()
    starts = [m.start() for m in re.finditer(r'<section\b', src)]
    if len(starts) != 53:
        raise SystemExit('expected 53 sections, got %d' % len(starts))
    old_p2 = src[starts[1]:starts[2]]
    if 'data-kind="INTRO"' not in old_p2:
        raise SystemExit('P2 is not the INTRO slide; aborting')
    out = src[:starts[1]] + NEW_P2 + src[starts[2]:]
    if '</head>' not in out:
        raise SystemExit('no </head> found')
    out = out.replace('</head>', CSS + '</head>', 1)
    open(DST, 'w', encoding='utf-8').write(out)
    print('wrote %s (%d bytes)' % (DST, os.path.getsize(DST)))
    print('base64 portrait removed:', 'data:image/jpeg;base64' not in out)
    print('v19 portrait ref:', 'assets/optimized/v19_portrait.png' in out)
    print('sections:', len(re.findall(r'<section\b', out)))


if __name__ == '__main__':
    main()
