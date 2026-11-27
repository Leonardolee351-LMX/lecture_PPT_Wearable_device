# -*- coding: utf-8 -*-
"""Build V1.10 from V1.9: fix the hands-on QR interaction on P28 / P38.

Diagnosis (verified in a real browser):
  * the QR payloads are correct and the cloud sticky-board is healthy
    (connect / post / 3s refresh all work)
  * the deck displayed the QR at only 108x108 px -> too small to scan on a projector
  * the printed URL omitted `sharecode=YKCKBEF3AT` -> looks broken / unusable
  * notes posted from phones never appeared on the projected deck slide -> closed loop broken

Changes (P28 + P38 only):
  * `.qr-strip` -> `.qr-panel`: 224px QR, left image / right info, no top-bottom stack
  * full clickable URL with sharecode
  * "在课件内打开实时投屏" button -> lazy-loaded full-slide iframe overlay (Esc to close)
    so students' notes are visible on the projected slide; offline/print unaffected
  * all original copy, local whiteboard textareas and buttons are preserved

Re-runnable: reads V1.9, writes V1.10, never mutates V1.9.
"""
import re
import os

SRC = 'Health_by_Design_Lecture_v1_9.html'
DST = 'Health_by_Design_Lecture_v1_10.html'
BASE = 'https://health-sticky-wall.app.workbuddy.host/?sharecode=YKCKBEF3AT&board='

OLD = {
    28: '''<div class="qr-strip">
<img src="assets/qr/board-sensor.png" alt="扫码进入身体信号共创便利贴网页"/>
<div><div class="eyebrow accent">SCAN · 微信扫码</div><h3>手机端实时便利贴</h3><p>扫码进入网页 → 选择 HEAD / HAND / BODY → 贴关键词；投屏每 3 秒自动刷新。</p><p class="small">health-sticky-wall.app.workbuddy.host/?board=sensor</p></div>
</div>''',
    38: '''<div class="qr-strip">
<img src="assets/qr/board-game.png" alt="扫码进入游戏机制共创便利贴网页"/>
<div><div class="eyebrow accent">SCAN · 微信扫码</div><h3>手机端实时便利贴</h3><p>扫码进入网页 → 选择 WHAT / WHY / WHERE ELSE → 贴机制关键词；投屏每 3 秒自动刷新。</p><p class="small">health-sticky-wall.app.workbuddy.host/?board=game</p></div>
</div>''',
}

CFG = {
    28: dict(board='sensor', lanes='HEAD / HAND / BODY', title='三组共创白板',
             hint='贴关键词', img='board-sensor.png',
             alt='扫码进入身体信号共创便利贴网页'),
    38: dict(board='game', lanes='WHAT / WHY / WHERE ELSE', title='把游戏机制贴上来',
             hint='贴机制关键词', img='board-game.png',
             alt='扫码进入游戏机制共创便利贴网页'),
}


def qr_panel(c):
    url = BASE + c['board']
    url_esc = url.replace('&', '&amp;')
    return '''<div class="qr-panel">
<figure class="qr-figure"><img src="assets/qr/%s" alt="%s" loading="eager" data-zoom="%s"/><figcaption>点击放大 &nbsp;·&nbsp; 微信扫码</figcaption></figure>
<div class="qr-info"><div class="eyebrow accent">SCAN &nbsp;·&nbsp; 微信扫码</div><h3>手机端实时便利贴</h3><p>扫码进入网页 → 选择 %s → %s；点二维码可放大，教师点下方按钮可在课件内实时投屏。</p><a class="qr-link" href="%s" target="_blank" rel="noopener">%s &nbsp;↗</a><button class="live-btn" type="button" data-live="%s">▶ &nbsp;在课件内打开实时投屏</button></div>
</div>''' % (c['img'], c['alt'], c['board'], c['lanes'], c['hint'], url_esc, url_esc, c['board'])


def qrzoom(c):
    url = BASE + c['board']
    url_esc = url.replace('&', '&amp;')
    return '''<div class="qrzoom-overlay" id="qrzoom-%s" hidden>
<div class="livewall-bar"><span>SCAN &nbsp;·&nbsp; %s &nbsp;·&nbsp; 放大扫码</span><button type="button" data-close-overlay>收起 &nbsp;✕</button></div>
<div class="qrzoom-body"><img src="assets/qr/%s" alt="放大后的%s"/><div class="qrzoom-side"><div class="eyebrow accent">SCAN &nbsp;·&nbsp; 微信扫码</div><h3>扫码贴上你的便利贴</h3><p>手机扫码 → 选择 %s 分区 → 写下关键词并贴上；教室投屏每 3 秒自动刷新。</p><a href="%s" target="_blank" rel="noopener">%s &nbsp;↗</a><p class="livewall-tip">点击空白处或按 ESC 收起，返回课件。</p></div></div>
</div>''' % (c['board'], c['title'], c['img'], c['alt'], c['lanes'], url_esc, url_esc)


def overlay(c):
    url = (BASE + c['board'] + '#wall').replace('&', '&amp;')
    return '''<div class="livewall-overlay" id="livewall-%s" hidden>
<div class="livewall-bar"><span>LIVE &nbsp;·&nbsp; %s &nbsp;·&nbsp; 学生实时便利贴（每 3 秒自动刷新）</span><button type="button" data-close-live>收起 &nbsp;✕</button></div>
<iframe data-src="%s" title="学生实时便利贴投屏"></iframe>
<p class="livewall-tip">此投屏需联网；离线时可继续使用本地白板或纸质便利贴。按 ESC 或点「收起」返回课件。</p>
</div>''' % (c['board'], c['title'], url)


CSS = '''
<style id="v110-live-qr">
/* Large scannable QR + in-deck live projection (P28 / P38) */
/* reclaim vertical space so nothing collides with heading / footer */
.slide[data-title="三组共创白板。"] .content,
.slide[data-title="把游戏机制贴上来。"] .content{gap:8px}
.slide[data-title="三组共创白板。"] .workgrid textarea,
.slide[data-title="把游戏机制贴上来。"] .workgrid textarea{height:108px}
.qr-panel{display:grid;grid-template-columns:200px 1fr;gap:20px;align-items:stretch;background:var(--surface);border:1px solid var(--hairline);border-left:5px solid var(--accent-on-light);padding:8px 16px;min-width:0}
.qr-panel .qr-figure{margin:0;display:flex;flex-direction:column;gap:2px;justify-content:center}
.qr-panel .qr-figure img{width:200px;height:200px;object-fit:contain;background:#fff;padding:7px;border:1px solid var(--hairline);image-rendering:pixelated;cursor:zoom-in}
.qr-panel .qr-figure figcaption{font-size:10px;letter-spacing:.06em;font-weight:800;color:var(--muted);text-align:center}
.qr-panel .qr-info{display:flex;flex-direction:column;justify-content:center;gap:5px;min-width:0}
.qr-panel .qr-info h3{font-size:21px;margin:0}
.qr-panel .qr-info p{font-size:14px;line-height:1.4;margin:0}
.qr-panel .qr-link{font-size:11px;color:var(--accent-on-light,var(--accent));text-decoration:underline;overflow-wrap:anywhere;line-height:1.35}
.qr-panel .live-btn{align-self:flex-start;margin-top:1px;font-size:14px;font-weight:800;padding:7px 14px;border:1px solid var(--ink);background:var(--p-acid,#d8fa57);color:var(--p-ink,#171b16);cursor:pointer}
.qr-panel .live-btn:hover{filter:brightness(1.06)}
/* click-to-zoom QR for the back rows */
.slide > .qrzoom-overlay{position:absolute;inset:0;z-index:61;display:flex;flex-direction:column;gap:14px;padding:22px 40px;background:var(--paper)}
.slide > .qrzoom-overlay[hidden]{display:none}
.qrzoom-body{flex:1;min-height:0;display:grid;grid-template-columns:min(52vh,410px) 1fr;gap:40px;align-items:center}
.qrzoom-body img{width:100%;max-height:100%;object-fit:contain;background:#fff;padding:12px;border:1px solid var(--hairline);image-rendering:pixelated}
.qrzoom-side{display:flex;flex-direction:column;gap:14px;min-width:0}
.qrzoom-side h3{font-size:36px;line-height:1.2;margin:0}
.qrzoom-side p{font-size:18px;line-height:1.5;color:var(--muted);margin:0}
.qrzoom-side a{font-size:15px;color:var(--accent-on-light,var(--accent));text-decoration:underline;overflow-wrap:anywhere}
.slide > .livewall-overlay{position:absolute;inset:0;z-index:60;display:flex;flex-direction:column;gap:10px;padding:22px 40px;background:var(--paper)}
.slide > .livewall-overlay[hidden]{display:none}
.livewall-bar{display:flex;justify-content:space-between;align-items:center;gap:16px;font-size:14px;font-weight:800;letter-spacing:.06em;border-bottom:1px solid var(--line);padding-bottom:8px}
.livewall-bar button{font-size:14px;padding:6px 14px;border:1px solid var(--ink);background:var(--surface);cursor:pointer;flex:none}
.livewall-overlay iframe{flex:1;min-height:0;width:100%;border:1px solid var(--hairline);background:#fff}
.livewall-tip{font-size:12px;color:var(--muted);margin:0;flex:none}
</style>
'''

JS = '''
<script id="v110-live-js">
(function(){
  document.querySelectorAll('[data-live]').forEach(function(b){
    b.addEventListener('click',function(){
      var ov=document.getElementById('livewall-'+b.getAttribute('data-live'));
      if(!ov) return;
      var fr=ov.querySelector('iframe');
      if(fr && !fr.getAttribute('src')) fr.src=fr.getAttribute('data-src');
      ov.hidden=false;
    });
  });
  document.querySelectorAll('[data-close-live]').forEach(function(b){
    b.addEventListener('click',function(){
      var ov=b.closest('.livewall-overlay'); if(ov) ov.hidden=true;
    });
  });
  document.querySelectorAll('[data-zoom]').forEach(function(im){
    im.addEventListener('click',function(){
      var ov=document.getElementById('qrzoom-'+im.getAttribute('data-zoom'));
      if(ov) ov.hidden=false;
    });
  });
  document.querySelectorAll('[data-close-overlay]').forEach(function(b){
    b.addEventListener('click',function(e){
      e.stopPropagation(); var ov=b.closest('.qrzoom-overlay'); if(ov) ov.hidden=true;
    });
  });
  document.addEventListener('keydown',function(e){
    if(e.key==='Escape') document.querySelectorAll('.livewall-overlay,.qrzoom-overlay').forEach(function(o){o.hidden=true});
  });
})();
</script>
'''


def main():
    src = open(SRC, encoding='utf-8').read()
    starts = [m.start() for m in re.finditer(r'<section\b', src)]
    if len(starts) != 53:
        raise SystemExit('expected 53 sections, got %d' % len(starts))

    out = src
    # replace from the back so earlier offsets stay valid
    for pg in (38, 28):
        left, right = starts[pg - 1], starts[pg]
        sec = src[left:right]
        if OLD[pg] not in sec:
            raise SystemExit('P%d qr-strip not found' % pg)
        new_sec = sec.replace(OLD[pg], qr_panel(CFG[pg]), 1)
        new_sec = new_sec.replace('</section>', overlay(CFG[pg]) + qrzoom(CFG[pg]) + '</section>', 1)
        out = out[:left] + new_sec + out[right:]

    out = out.replace('</head>', CSS + '</head>', 1)
    if '</body>' not in out:
        raise SystemExit('no </body> found')
    out = out.replace('</body>', JS + '</body>', 1)

    open(DST, 'w', encoding='utf-8').write(out)
    print('wrote %s (%d bytes)' % (DST, os.path.getsize(DST)))
    print('sections:', len(re.findall(r'<section\b', out)))
    print('qr-strip left:', out.count('class="qr-strip"'))
    print('qr-panel:', out.count('class="qr-panel"'))
    print('live overlays:', out.count('class="livewall-overlay"'))
    print('full sharecode URLs:', out.count('sharecode=YKCKBEF3AT'))


if __name__ == '__main__':
    main()
