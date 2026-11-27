# -*- coding: utf-8 -*-
"""Build V1.11 from V1.9: turn the QR interaction into a real live board.

New structure (55 slides):
  P28  full-screen giant QR  (sensor)   <- replaces old P28 whiteboard
  P29  LIVE TAG WALL         (sensor)   <- new
  P39  full-screen giant QR  (game)     <- replaces old P38 whiteboard (shifted)
  P40  LIVE TAG WALL         (game)     <- new

The live wall talks to the cloud directly from file:// (verified: SDK works,
CORS ok). Every note posted from a phone becomes a tag in its lane column;
the presenter can X a tag (locally hidden + localStorage persisted).
No anon DELETE policy is opened (that would let any student wipe the board).

All page numbers are remapped systematically: footers, TOC data-go,
NAV_GROUPS ranges and Pxx-Pyy labels.
"""
import re
import os

SRC = 'Health_by_Design_Lecture_v1_9.html'
DST = 'Health_by_Design_Lecture_v1_11.html'
TOTAL = 55
BASE = 'https://health-sticky-wall.app.workbuddy.host/?sharecode=YKCKBEF3AT&board='
SDK_URL = 'https://cdn.jsdelivr.net/npm/@tencent-ai/workbuddy-cloud-sdk@dev/lib/index.global.js'


def remap(n):
    """old page number -> new page number after inserting 2 slides"""
    if n <= 28:
        return n
    if n <= 38:
        return n + 1
    return n + 2


CFG = {
    'sensor': dict(
        qr=28, wall=29, level='02', board='sensor',
        qr_title='扫码，贴上你的组合。',
        qr_sub='手机扫码（或点网址）→ 选 HEAD / HAND / BODY → 写下关键词；下一页实时呈现。',
        wall_title='实时共创墙 · 身体与信号',
        wall_sub='每条发送都是一个 tag，实时贴上；主讲人点 ✕ 可移除。',
        qrimg='assets/qr/board-sensor.png',
        lanes=[('head', 'HEAD · 头', '头部动作 / 可测信号 / 反馈方式'),
               ('hand', 'HAND · 手', '手部动作 / 可测信号 / 反馈方式'),
               ('body', 'BODY · 身', '躯干姿态 / 可测信号 / 反馈方式')],
    ),
    'game': dict(
        qr=39, wall=40, level='03', board='game',
        qr_title='扫码，贴上你的机制。',
        qr_sub='手机扫码（或点网址）→ 选 WHAT / WHY / WHERE ELSE → 写下机制关键词；下一页实时呈现。',
        wall_title='实时共创墙 · 游戏机制',
        wall_sub='每条发送都是一个 tag，实时贴上；主讲人点 ✕ 可移除。',
        qrimg='assets/qr/board-game.png',
        lanes=[('what', 'WHAT · 游戏与行为', '什么游戏 / 我做了什么'),
               ('why', 'WHY · 机制与动机', '它给我什么反馈 / 为什么想继续'),
               ('where', 'WHERE ELSE · 迁移设想', '能否用到健康场景')],
    ),
}

QR_TPL = '''<section class="slide live-qr-page" data-kind="HANDS-ON WORKSPACE" data-level="__LEVEL__" data-note="全屏扫码页：学生用微信扫码或点网址进入线上共创页，选择分区并贴上关键词；下一页课件实时接收并贴成 tag。" data-title="__QRTITLE__"><div class="top"><div class="brand"><i class="mark"></i> HEALTH BY DESIGN / LEVEL __LEVEL__</div><div class="kind">LIVE &nbsp;·&nbsp; SCAN TO JOIN</div></div><div class="heading"><h1>__QRTITLE__</h1><p class="subtitle">__QRSUB__</p></div><div class="content"><div class="liveqr-split"><figure class="liveqr-fig"><img src="__QRIMG__" alt="扫码进入实时共创便利贴" loading="eager"/><figcaption>微信扫码 &nbsp;·&nbsp; 超大二维码，教室后排也可扫</figcaption></figure><div class="liveqr-side"><div class="eyebrow accent">LIVE BOARD &nbsp;·&nbsp; __LEVEL__ / 共创入口</div><h2>每个人的一条关键词，<br/>都会贴到下一页。</h2><p>扫码进入网页后，选一个分区写下关键词并「贴上来」。教室投屏会自动接收，每 2 秒刷新；主讲人可在下一页叉掉不合适的便利贴。</p><a class="liveqr-link" href="__URL__" target="_blank" rel="noopener">__URL__ &nbsp;↗</a><div class="liveqr-cta">▶ &nbsp;翻到下一页，开启实时共创墙</div></div></div></div><div class="footer"><div class="source">ART × TECHNOLOGY / HEALTHCARE INTELLIGENCE</div><div class="num">__QRPAGE__ / 55</div></div></section>'''

LANE_TPL = '''<div class="livelane" data-lane="__KEY__"><header><span>__LABEL__</span><small data-lanecount>0</small></header><p class="lane-hint">__HINT__</p><div class="lane-body" data-lane-body="__KEY__"><p class="live-empty">等待第一条…</p></div></div>'''

WALL_TPL = '''<section class="slide live-wall-page" id="livewall-__BOARD__" data-board="__BOARD__" data-kind="HANDS-ON WORKSPACE" data-level="__LEVEL__" data-note="实时标签墙：课件直连云端 public.notes，按 board 过滤、按 lane 分三列贴 tag；每 2 秒刷新。主讲人点 tag 上的 ✕ 会本地隐藏并写入 localStorage，不影响学生端。" data-title="__WALLTITLE__"><div class="top"><div class="brand"><i class="mark"></i> HEALTH BY DESIGN / LEVEL __LEVEL__</div><div class="kind">LIVE BOARD &nbsp;·&nbsp; REAL TIME</div></div><div class="heading"><h1>__WALLTITLE__</h1><p class="subtitle">__WALLSUB__</p></div><div class="content"><div class="livebar"><span class="livestate" data-livestate>等待连接…</span><span class="livecount" data-livecount>0 张便利贴</span><div class="livebar-actions"><a class="livebar-link" href="__URL__" target="_blank" rel="noopener">在线墙 &nbsp;↗</a><button type="button" data-live-toggle>暂停</button><button type="button" data-live-restore>恢复已叉掉的</button></div></div><div class="livelanes">__LANES__</div></div><div class="footer"><div class="source">LIVE &nbsp;·&nbsp; 学生手机端每发一条，这里就多一张 tag</div><div class="num">__WALLPAGE__ / 55</div></div></section>'''


def url_for(board):
    return (BASE + board).replace('&', '&amp;')


def build_qr(c):
    return (QR_TPL.replace('__LEVEL__', c['level'])
            .replace('__QRTITLE__', c['qr_title'])
            .replace('__QRSUB__', c['qr_sub'])
            .replace('__QRIMG__', c['qrimg'])
            .replace('__URL__', url_for(c['board']))
            .replace('__QRPAGE__', str(c['qr'])))


def build_wall(c):
    lanes = ''.join(LANE_TPL.replace('__KEY__', k).replace('__LABEL__', lab).replace('__HINT__', hint)
                    for k, lab, hint in c['lanes'])
    return (WALL_TPL.replace('__BOARD__', c['board'])
            .replace('__LEVEL__', c['level'])
            .replace('__WALLTITLE__', c['wall_title'])
            .replace('__WALLSUB__', c['wall_sub'])
            .replace('__LANES__', lanes)
            .replace('__WALLPAGE__', str(c['wall'])))


CSS = '''
<style id="v111-live-board">
/* ---- full-screen giant QR page ---- */
.live-qr-page .content{justify-content:center}
.liveqr-split{flex:1;min-height:0;display:grid;grid-template-columns:minmax(0,1.02fr) minmax(0,.98fr);gap:44px;align-items:center}
.liveqr-fig{margin:0;display:flex;flex-direction:column;gap:10px;align-items:center;min-width:0}
.liveqr-fig img{width:min(100%,520px);max-height:min(100%,560px);object-fit:contain;background:#fff;padding:16px;border:1px solid var(--hairline);box-shadow:0 18px 44px rgba(24,32,22,.14);image-rendering:pixelated}
.liveqr-fig figcaption{font-size:13px;font-weight:800;letter-spacing:.08em;color:var(--muted)}
.liveqr-side{min-width:0;display:flex;flex-direction:column;gap:16px}
.liveqr-side h2{font-size:38px;line-height:1.22;letter-spacing:-.02em;margin:0}
.liveqr-side p{font-size:18px;line-height:1.6;color:var(--muted);margin:0}
.liveqr-link{font-size:13px;color:var(--accent-on-light,var(--accent));text-decoration:underline;overflow-wrap:anywhere;line-height:1.5}
.liveqr-cta{align-self:flex-start;margin-top:6px;font-size:16px;font-weight:800;padding:11px 18px;background:var(--p-acid,#d8fa57);color:var(--p-ink,#171b16);border:1px solid var(--ink)}
/* ---- live tag wall ---- */
.live-wall-page .content{gap:12px}
.livebar{flex:none;display:flex;align-items:center;gap:18px;padding:8px 14px;border:1px solid var(--hairline);background:var(--surface);font-size:14px}
.livestate{font-weight:800}
.livestate.is-err{color:#a33}
.livecount{color:var(--muted)}
.livebar-actions{margin-left:auto;display:flex;gap:8px}
.livebar-actions button{font-size:12px;padding:5px 11px;border:1px solid var(--hairline);background:var(--paper);cursor:pointer}
.livebar-actions button:hover{background:var(--p-jade-050,#eef5ec)}
.livelanes{flex:1;min-height:0;display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.livelane{min-height:0;display:flex;flex-direction:column;border:1px solid var(--hairline);background:var(--surface)}
.livelane>header{flex:none;display:flex;justify-content:space-between;align-items:center;padding:9px 14px;border-bottom:1px solid var(--hairline);font-size:19px;font-weight:800}
.livelane>header small{font-size:14px;color:var(--muted)}
.lane-hint{flex:none;margin:0;padding:6px 14px;font-size:12px;color:var(--muted);border-bottom:1px dashed var(--hairline)}
.lane-body{flex:1;min-height:0;overflow:auto;padding:14px;display:flex;flex-wrap:wrap;align-content:flex-start;gap:11px}
.live-empty{font-size:14px;color:var(--muted);margin:0}
.tag{position:relative;max-width:100%;min-width:96px;padding:11px 26px 9px 12px;font-size:15px;line-height:1.35;box-shadow:0 5px 12px rgba(24,32,22,.14);transform:rotate(var(--tilt,0deg));word-break:break-word}
.tag .tagtext{display:block}
.tag small{display:block;font-size:10px;opacity:.6;margin-top:5px;letter-spacing:.04em}
.tag .tagx{position:absolute;top:2px;right:4px;border:0;background:transparent;cursor:pointer;font-size:14px;line-height:1;opacity:.45;padding:2px 4px}
.tag .tagx:hover{opacity:1;color:#a11}
@media print{
  .livebar-actions{display:none}
  .live-empty{display:block}
}
</style>
'''

JS = '''
<script id="v111-live-js">
(function(){
  'use strict';
  var PUB = {
    endpoint:'https://health-sticky-wall.app.workbuddy.host',
    oauthRelayBaseUrl:'https://www.workbuddy.cn/v2/as/genie-baas/oauth',
    publishableKey:'wbpk_WTtMOoRN7BGMkhd2IUjdjP_xrRw0VQhUSPqMs6WXYpeABe2LJXOHIGl'
  };
  var PALETTE = {acid:'#d8fa57', jade:'#c7e5cc', sky:'#cfe3f2', rose:'#f3d8d2'};
  var TILTS = ['-1.2deg','.8deg','-.6deg','1.4deg','-.9deg','.5deg'];
  var KEY = 'hbd_hidden_notes_v111';
  var hidden = [];
  try { hidden = JSON.parse(localStorage.getItem(KEY) || '[]'); } catch (e) { hidden = []; }
  function saveHidden(){ try { localStorage.setItem(KEY, JSON.stringify(hidden)); } catch (e) {} }

  var pages = [].slice.call(document.querySelectorAll('.live-wall-page'));
  var cloud = null, poll = null, active = null, paused = false;
  var cache = {};

  function state(page, text, isErr){
    var el = page.querySelector('[data-livestate]');
    if (el) { el.textContent = text; el.className = 'livestate' + (isErr ? ' is-err' : ''); }
  }
  function stamp(v){
    if (!v) return '';
    var d = new Date(v);
    if (isNaN(d.getTime())) return '';
    return ('0'+d.getHours()).slice(-2)+':'+('0'+d.getMinutes()).slice(-2);
  }
  function esc(s){
    return String(s == null ? '' : s).replace(/[&<>"']/g, function(c){
      return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];
    });
  }

  function ensureCloud(page){
    if (cloud) return true;
    // SDK is loaded as a static async <script> in <head>; just wait until it is ready.
    if (!window.WorkBuddyCloud) {
      state(page, '离线 / 组件未就绪 · 联网后自动重连', true);
      return false;
    }
    try { cloud = window.WorkBuddyCloud.createWorkBuddyCloud(PUB); return true; }
    catch (e) { state(page, '连接失败：' + e.message, true); return false; }
  }

  function render(page, rows){
    var board = page.getAttribute('data-board');
    cache[board] = rows;
    var boxes = page.querySelectorAll('[data-lane-body]');
    var counts = {};
    for (var i = 0; i < boxes.length; i++) counts[boxes[i].getAttribute('data-lane-body')] = 0;
    var visible = rows.filter(function(r){ return hidden.indexOf(String(r.id)) < 0; });
    for (var j = 0; j < boxes.length; j++) {
      var lane = boxes[j].getAttribute('data-lane-body');
      var list = visible.filter(function(r){ return r.lane === lane; });
      counts[lane] = list.length;
      if (!list.length) {
        boxes[j].innerHTML = '<p class="live-empty">等待第一条…</p>';
        continue;
      }
      boxes[j].innerHTML = list.map(function(r, k){
        var bg = PALETTE[r.color] || PALETTE.acid;
        var tilt = TILTS[(k + lane.length) % TILTS.length];
        return '<div class="tag" style="background:' + bg + ';--tilt:' + tilt + '">' +
          '<button class="tagx" type="button" data-hide="' + esc(r.id) + '" title="叉掉这张">✕</button>' +
          '<span class="tagtext">' + esc(r.body) + '</span>' +
          '<small>' + (stamp(r.created_at) || 'LIVE') + ' · 手机端</small></div>';
      }).join('');
    }
    var heads = page.querySelectorAll('.livelane');
    for (var h = 0; h < heads.length; h++) {
      var c = heads[h].querySelector('[data-lanecount]');
      if (c) c.textContent = String(counts[heads[h].getAttribute('data-lane')] || 0);
    }
    var cnt = page.querySelector('[data-livecount]');
    if (cnt) cnt.textContent = visible.length + ' 张便利贴' + (hidden.length ? ' · 已叉掉 ' + hidden.length : '');
  }

  function load(page){
    if (!ensureCloud(page) || !cloud || paused) return;
    var board = page.getAttribute('data-board');
    cloud.database.from('notes')
      .select('id,board,lane,body,color,created_at')
      .eq('board', board)
      .order('created_at', {ascending:true})
      .limit(300)
      .then(function(res){
        if (res && res.error) throw res.error;
        var rows = (res && Array.isArray(res.data)) ? res.data : [];
        render(page, rows);
        state(page, '● 已连接 · 实时接收中（每 2 秒刷新）');
      })
      .catch(function(err){
        state(page, '连接失败：' + ((err && err.message) || '请检查网络'), true);
      });
  }

  function start(page){
    if (active === page) return;
    active = page;
    if (poll) { clearInterval(poll); poll = null; }
    load(page);
    poll = setInterval(function(){ if (active && !paused) load(active); }, 2000);
  }
  function stop(){
    active = null;
    if (poll) { clearInterval(poll); poll = null; }
  }

  // which live wall is on screen?
  setInterval(function(){
    var on = null;
    for (var i = 0; i < pages.length; i++) {
      if (pages[i].classList.contains('active')) { on = pages[i]; break; }
    }
    if (on) start(on); else stop();
  }, 400);

  // presenter actions (event delegation, works for both boards)
  document.addEventListener('click', function(e){
    var t = e.target;
    if (t && t.hasAttribute && t.hasAttribute('data-hide')) {
      var id = String(t.getAttribute('data-hide'));
      if (hidden.indexOf(id) < 0) hidden.push(id);
      saveHidden();
      if (active) render(active, cache[active.getAttribute('data-board')] || []);
      return;
    }
    if (t && t.hasAttribute && t.hasAttribute('data-live-restore')) {
      hidden = []; saveHidden();
      if (active) render(active, cache[active.getAttribute('data-board')] || []);
      return;
    }
    if (t && t.hasAttribute && t.hasAttribute('data-live-toggle')) {
      paused = !paused;
      t.textContent = paused ? '继续' : '暂停';
      if (active) state(active, paused ? '已暂停 · 点「继续」恢复接收' : '● 已连接 · 实时接收中（每 2 秒刷新）');
    }
  });
})();
</script>
'''


def remap_text(s):
    """remap every hard-coded page number in TOC / nav / footer"""
    s = re.sub(r'(class="num">)(\d+)( / )53', lambda m: m.group(1) + str(remap(int(m.group(2)))) + m.group(3) + str(TOTAL), s)
    s = re.sub(r'data-go="(\d+)"', lambda m: 'data-go="%d"' % remap(int(m.group(1))), s)
    s = re.sub(r"\['([^']+)',(\d+),(\d+)\]", lambda m: "['%s',%d,%d]" % (m.group(1), remap(int(m.group(2))), remap(int(m.group(3)))), s)
    s = re.sub(r'P(\d+)[–-]P(\d+)', lambda m: 'P%02d–P%02d' % (remap(int(m.group(1))), remap(int(m.group(2)))), s)
    return s


def main():
    src = open(SRC, encoding='utf-8').read()
    starts = [m.start() for m in re.finditer(r'<section\b', src)]
    if len(starts) != 53:
        raise SystemExit('expected 53 sections, got %d' % len(starts))
    sections = [src[starts[i]:(starts[i + 1] if i + 1 < len(starts) else len(src))] for i in range(len(starts))]

    out_sections = []
    for idx, sec in enumerate(sections, start=1):
        if idx == 28:
            out_sections.append(build_qr(CFG['sensor']))
            out_sections.append(build_wall(CFG['sensor']))
        elif idx == 38:
            out_sections.append(build_qr(CFG['game']))
            out_sections.append(build_wall(CFG['game']))
        else:
            out_sections.append(remap_text(sec))

    # head + body: split at first <section, keep prefix (head) and suffix after last section
    prefix = src[:starts[0]]
    suffix = src[starts[-1] + len(sections[-1]):]
    # sections[-1] already runs to end of file for the last one, so suffix should be '' typically
    body = ''.join(out_sections)
    out = remap_text(prefix) + body + remap_text(suffix)
    # the 02 "共创工作坊" subsection must also cover the newly inserted live wall (P29)
    out = out.replace("['共创工作坊',27,28]", "['共创工作坊',27,29]")
    # SDK as a static async script in head (verified working from file://), then CSS + JS
    out = out.replace('</head>', '<script async src="' + SDK_URL + '"></script>\n' + CSS + '</head>', 1)
    if '</body>' not in out:
        raise SystemExit('no </body>')
    out = out.replace('</body>', JS + '</body>', 1)

    open(DST, 'w', encoding='utf-8').write(out)
    nums = re.findall(r'class="num">(\d+) / 55', out)
    print('wrote %s (%d bytes)' % (DST, os.path.getsize(DST)))
    print('sections:', len(re.findall(r'<section class="slide', out)))
    print('footer pages:', len(nums), 'sequence ok:', nums == [str(i) for i in range(1, TOTAL + 1)])
    print('live qr pages:', out.count('live-qr-page'), '| live walls:', out.count('class="slide live-wall-page'))
    print('data-go count:', len(re.findall(r'data-go="(\d+)"', out)))
    print('old /53 left:', out.count('/ 53'))


if __name__ == '__main__':
    main()
