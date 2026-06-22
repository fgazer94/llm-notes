/**
 * Timeline Dial — presenter mode (magnetic cards + iframe preview + 逐字稿)
 * Overview grid (O / Esc): see timeline-deck/OVERVIEW-MODE.md — iframe ?preview=N lazy load.
 * Adapted from html-ppt-skill (MIT © lewis) — https://github.com/lewislulu/html-ppt-skill
 */
(function () {
  'use strict';

  var DESIGN_W = 1920;
  var DESIGN_H = 1080;

  function channelName() {
    return 'timeline-dial-presenter-' + location.pathname;
  }

  function getPreviewIdx() {
    var m = /[?&]preview=(\d+)/.exec(location.search || '');
    return m ? parseInt(m[1], 10) - 1 : -1;
  }

  function getEpochSections() {
    var col = document.getElementById('content-col');
    if (!col) return [];
    return Array.prototype.slice.call(col.querySelectorAll('.epoch'));
  }

  /* ── Preview-only (?preview=N) for presenter / overview iframes ── */
  var previewModeBound = false;

  function applyExportHandoutScale() {
    var qs = new URLSearchParams(location.search || '');
    if (qs.get('export') !== '1') return;
    var scale = parseFloat(qs.get('scale') || '1.4', 10);
    if (!isFinite(scale) || scale < 1 || scale > 2) scale = 1.4;
    document.documentElement.setAttribute('data-export', '1');
    document.documentElement.style.setProperty('--preview-scale', String(scale));
  }

  function initPreviewMode() {
    var previewIdx = getPreviewIdx();
    if (previewIdx < 0) return false;

    var sections = getEpochSections();
    if (!sections.length) return false;
    if (previewIdx >= sections.length) previewIdx = sections.length - 1;

    function showEpoch(i) {
      sections = getEpochSections();
      if (!sections.length) return;
      i = Math.max(0, Math.min(sections.length - 1, i));
      sections.forEach(function (s, j) {
        var on = j === i;
        s.classList.toggle('is-preview-active', on);
        s.style.display = on ? '' : 'none';
      });
    }

    showEpoch(previewIdx);

    if (!previewModeBound) {
      previewModeBound = true;
      document.documentElement.setAttribute('data-preview', '1');
      document.body.setAttribute('data-preview', '1');
      applyExportHandoutScale();
      document.querySelectorAll(
        '.notes-overlay, .timeline-overview, .timeline-concept-map, aside.notes, .speaker-notes'
      ).forEach(function (el) {
        el.style.display = 'none';
      });

      window.addEventListener('message', function (e) {
        if (!e.data || e.data.type !== 'preview-goto') return;
        var n = parseInt(e.data.idx, 10);
        if (n >= 0) showEpoch(n);
      });

      try {
        if (window.parent) {
          window.parent.postMessage({ type: 'preview-ready' }, '*');
        }
      } catch (err) { /* ignore */ }
    }

    return true;
  }

  function bootPreviewWhenReady() {
    if (initPreviewMode()) return;
    window.addEventListener('timeline-dial-ready', function () {
      initPreviewMode();
    }, { once: true });
  }

  function buildPresenterHTML(deckUrl, slideMeta, total, startIdx, chName) {
    var metaJSON = JSON.stringify(slideMeta);
    var deckUrlJSON = JSON.stringify(deckUrl);
    var channelJSON = JSON.stringify(chName);
    var storageKey = 'timeline-dial-presenter:' + location.pathname;

    return '<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><title>Timeline · Presenter</title><style>' +
      '*{margin:0;padding:0;box-sizing:border-box}' +
      'html,body{width:100%;height:100%;overflow:hidden;background:#eef1f6;color:#1f2328;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","Noto Sans SC",sans-serif}' +
      '#stage{position:absolute;inset:0;overflow:hidden}' +
      '.pcard{position:absolute;background:#fff;border:1px solid rgba(31,35,40,.12);border-radius:12px;box-shadow:0 4px 24px rgba(31,35,40,.08);display:flex;flex-direction:column;overflow:hidden;min-width:180px;min-height:100px}' +
      '.pcard.dragging{box-shadow:0 12px 40px rgba(31,35,40,.14),0 0 0 2px rgba(9,105,218,.45);border-color:#0969da;z-index:9999}' +
      '.pcard.resizing{box-shadow:0 12px 40px rgba(31,35,40,.14),0 0 0 2px rgba(26,127,55,.45);border-color:#1a7f37;z-index:9999}' +
      '.pcard-head{display:flex;align-items:center;gap:8px;padding:8px 12px;background:#f6f8fa;border-bottom:1px solid rgba(31,35,40,.08);cursor:move;user-select:none;flex-shrink:0}' +
      '.pcard-dot{width:8px;height:8px;border-radius:50%;background:var(--dot-color,#0969da);flex-shrink:0}' +
      '.pcard-title{font-size:11px;letter-spacing:.12em;text-transform:uppercase;font-weight:700;color:#656d76;flex:1;min-width:0}' +
      '.pcard-meta{font-size:11px;color:#8c959f}' +
      '.edit-hint{font-size:10px;color:#8c959f;letter-spacing:.04em;white-space:nowrap}' +
      '.font-controls{display:flex;gap:4px;flex-shrink:0}' +
      '.font-btn,.hint-btn{background:#fff;border:1px solid rgba(31,35,40,.16);color:#1f2328;padding:2px 8px;border-radius:5px;font-size:11px;font-weight:600;cursor:pointer;line-height:1.4}' +
      '.font-btn:hover,.hint-btn:hover{background:#eef6ff;border-color:#0969da;color:#0969da}' +
      '.pcard-body{flex:1;position:relative;overflow:hidden;min-height:0}' +
      '.pcard-preview .pcard-body{background:#0d1117}' +
      '.pcard-preview iframe{position:absolute;top:0;left:0;width:' + DESIGN_W + 'px;height:' + DESIGN_H + 'px;border:none;transform-origin:top left;pointer-events:none}' +
      '.preview-end{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;color:#8c959f;font-size:14px;letter-spacing:.12em;background:#f6f8fa}' +
      '.pcard-notes .pcard-body{padding:14px 18px;overflow-y:auto;font-size:var(--notes-font-size,18px);line-height:1.75;color:#1f2328;cursor:text}' +
      '.pcard-notes .pcard-body:focus{outline:2px solid rgba(9,105,218,.25);outline-offset:-2px;background:#fafbfc}' +
      '.pcard-notes .pcard-body p{margin:0 0 .7em 0}' +
      '.pcard-notes .pcard-body strong{color:#bc4c00}' +
      '.pcard-notes .pcard-body em{color:#0969da;font-style:normal}' +
      '.pcard-notes .pcard-body .notes-zh,.pcard-notes .pcard-body .notes-zh-line{color:#424a53}' +
      '.pcard-notes .empty{color:#8c959f;font-style:italic}' +
      '.pcard-notes.is-saving .edit-hint::after{content:" · 已保存";color:#1a7f37}' +
      '.pcard-timer .pcard-body{display:flex;flex-direction:column;gap:14px;padding:18px 20px;justify-content:center}' +
      '.timer-display{font-family:"SF Mono",monospace;font-size:42px;font-weight:700;color:#1a7f37}' +
      '.timer-row{display:flex;align-items:center;gap:12px;font-size:14px;color:#656d76}' +
      '.timer-row .label{font-size:10px;letter-spacing:.15em;text-transform:uppercase;color:#8c959f}' +
      '.timer-row .val{color:#1f2328;font-weight:600;font-family:"SF Mono",monospace}' +
      '.timer-btn{background:#f6f8fa;border:1px solid rgba(31,35,40,.14);color:#1f2328;padding:6px 12px;border-radius:6px;font-size:12px;cursor:pointer}' +
      '.timer-btn:hover{background:#eef6ff;border-color:#0969da;color:#0969da}' +
      '.pcard-resize{position:absolute;right:0;bottom:0;width:18px;height:18px;cursor:nwse-resize;z-index:5}' +
      '.hint-bar{position:fixed;bottom:0;left:0;right:0;background:rgba(255,255,255,.96);border-top:1px solid rgba(31,35,40,.1);padding:6px 16px;font-size:11px;color:#656d76;display:flex;gap:14px;align-items:center;flex-wrap:wrap;z-index:1000}' +
      '.hint-bar kbd{background:#f6f8fa;padding:1px 6px;border-radius:3px;font-size:10px;border:1px solid rgba(31,35,40,.12);color:#424a53}' +
      '.hint-bar .hint-actions{margin-left:auto;display:flex;gap:8px;flex-wrap:wrap}' +
      'body.is-dragging-card *{user-select:none!important}' +
      'body.is-dragging-card iframe{pointer-events:none!important}' +
      'body.is-dragging-card .pcard-notes .pcard-body{pointer-events:none}' +
      '</style></head><body><div id="stage">' +
      '<div class="pcard pcard-preview" id="card-cur" style="--dot-color:#58a6ff"><div class="pcard-head" data-drag><span class="pcard-dot"></span><span class="pcard-title">CURRENT</span><span class="pcard-meta" id="cur-meta">—</span></div><div class="pcard-body"><iframe id="iframe-cur"></iframe></div><div class="pcard-resize" data-resize></div></div>' +
      '<div class="pcard pcard-preview" id="card-nxt" style="--dot-color:#bc8cff"><div class="pcard-head" data-drag><span class="pcard-dot"></span><span class="pcard-title">NEXT</span><span class="pcard-meta" id="nxt-meta">—</span></div><div class="pcard-body"><iframe id="iframe-nxt"></iframe></div><div class="pcard-resize" data-resize></div></div>' +
      '<div class="pcard pcard-notes" id="card-notes" style="--dot-color:#bc4c00"><div class="pcard-head" data-drag><span class="pcard-dot"></span><span class="pcard-title">SPEAKER SCRIPT · 逐字稿</span><span class="edit-hint">点击编辑 · 自动保存</span><span class="font-controls"><button type="button" class="font-btn" id="font-dec" title="缩小字号">A−</button><button type="button" class="font-btn" id="font-inc" title="放大字号">A+</button></span></div><div class="pcard-body" id="notes-body" contenteditable="true" spellcheck="true"></div><div class="pcard-resize" data-resize></div></div>' +
      '<div class="pcard pcard-timer" id="card-timer" style="--dot-color:#3fb950"><div class="pcard-head" data-drag><span class="pcard-dot"></span><span class="pcard-title">TIMER</span></div><div class="pcard-body"><div class="timer-display" id="timer-display">00:00</div><div class="timer-row"><span class="label">Epoch</span><span class="val" id="timer-count">1 / ' + total + '</span></div><div class="timer-controls"><button class="timer-btn" id="btn-prev">← Prev</button><button class="timer-btn" id="btn-next">Next →</button><button class="timer-btn" id="btn-reset">⏱ Reset</button></div></div><div class="pcard-resize" data-resize></div></div>' +
      '</div><div class="hint-bar"><span><kbd>↑↓←→</kbd> 同步观众窗</span><span><kbd>[</kbd> <kbd>]</kbd> 字号</span><span><kbd>R</kbd> 重置计时</span><span>逐字稿存 localStorage</span><span><kbd>Esc</kbd> 关闭</span><div class="hint-actions"><button type="button" class="hint-btn" id="reset-notes">重置逐字稿</button><button type="button" class="hint-btn" id="reset-layout">重置布局</button></div></div>' +
      '<script>(function(){' +
      'var slideMeta=' + metaJSON + ';var total=' + total + ';var idx=' + startIdx + ';' +
      'var deckUrl=' + deckUrlJSON + ';var STORAGE_KEY=' + JSON.stringify(storageKey) + ';' +
      'var bc;try{bc=new BroadcastChannel(' + channelJSON + ');}catch(e){}' +
      'var iframeCur=document.getElementById("iframe-cur");var iframeNxt=document.getElementById("iframe-nxt");' +
      'var notesBody=document.getElementById("notes-body");var curMeta=document.getElementById("cur-meta");var nxtMeta=document.getElementById("nxt-meta");' +
      'var timerDisplay=document.getElementById("timer-display");var timerCount=document.getElementById("timer-count");' +
      'var DW=' + DESIGN_W + ',DH=' + DESIGN_H + ';' +
      'function defaultLayout(){var w=window.innerWidth,h=window.innerHeight-36;return{"card-cur":{x:16,y:16,w:Math.round(w*.55)-24,h:Math.round(h*.62)-16},"card-nxt":{x:Math.round(w*.55)+8,y:16,w:w-Math.round(w*.55)-24,h:Math.round(h*.42)-16},"card-notes":{x:Math.round(w*.55)+8,y:Math.round(h*.42)+8,w:w-Math.round(w*.55)-24,h:h-Math.round(h*.42)-16},"card-timer":{x:16,y:Math.round(h*.62)+8,w:Math.round(w*.55)-24,h:h-Math.round(h*.62)-16}};}' +
      'function applyLayout(layout){Object.keys(layout).forEach(function(id){var el=document.getElementById(id),l=layout[id];if(el&&l){el.style.left=l.x+"px";el.style.top=l.y+"px";el.style.width=l.w+"px";el.style.height=l.h+"px";}});rescaleAll();}' +
      'function readLayout(){try{var s=localStorage.getItem(STORAGE_KEY);if(s)return JSON.parse(s);}catch(e){}return defaultLayout();}' +
      'function saveLayout(){var layout={};["card-cur","card-nxt","card-notes","card-timer"].forEach(function(id){var el=document.getElementById(id);if(el)layout[id]={x:parseInt(el.style.left,10)||0,y:parseInt(el.style.top,10)||0,w:parseInt(el.style.width,10)||300,h:parseInt(el.style.height,10)||200};});try{localStorage.setItem(STORAGE_KEY,JSON.stringify(layout));}catch(e){}}' +
      'function rescaleIframe(iframe){if(!iframe||iframe.style.display==="none")return;var body=iframe.parentElement,cw=body.clientWidth,ch=body.clientHeight;if(!cw||!ch)return;var s=Math.min(cw/DW,ch/DH);iframe.style.transform="scale("+s+")";var sw=DW*s,sh=DH*s;iframe.style.left=Math.max(0,(cw-sw)/2)+"px";iframe.style.top=Math.max(0,(ch-sh)/2)+"px";}' +
      'function rescaleAll(){rescaleIframe(iframeCur);rescaleIframe(iframeNxt);}window.addEventListener("resize",rescaleAll);' +
      'document.querySelectorAll("[data-drag]").forEach(function(handle){handle.addEventListener("mousedown",function(e){if(e.button!==0)return;var card=handle.closest(".pcard");if(!card)return;e.preventDefault();card.classList.add("dragging");document.body.classList.add("is-dragging-card");var sx=e.clientX,sy=e.clientY,sl=parseInt(card.style.left,10)||0,st=parseInt(card.style.top,10)||0;function onMove(ev){card.style.left=Math.max(0,Math.min(window.innerWidth-100,sl+ev.clientX-sx))+"px";card.style.top=Math.max(0,Math.min(window.innerHeight-50,st+ev.clientY-sy))+"px";}function onUp(){card.classList.remove("dragging");document.body.classList.remove("is-dragging-card");document.removeEventListener("mousemove",onMove);document.removeEventListener("mouseup",onUp);saveLayout();}document.addEventListener("mousemove",onMove);document.addEventListener("mouseup",onUp);});});' +
      'document.querySelectorAll("[data-resize]").forEach(function(handle){handle.addEventListener("mousedown",function(e){if(e.button!==0)return;var card=handle.closest(".pcard");if(!card)return;e.preventDefault();e.stopPropagation();card.classList.add("resizing");document.body.classList.add("is-dragging-card");var sx=e.clientX,sy=e.clientY,sw=parseInt(card.style.width,10)||card.offsetWidth,sh=parseInt(card.style.height,10)||card.offsetHeight;function onMove(ev){card.style.width=Math.max(180,sw+ev.clientX-sx)+"px";card.style.height=Math.max(100,sh+ev.clientY-sy)+"px";if(card.querySelector("iframe"))rescaleIframe(card.querySelector("iframe"));}function onUp(){card.classList.remove("resizing");document.body.classList.remove("is-dragging-card");document.removeEventListener("mousemove",onMove);document.removeEventListener("mouseup",onUp);rescaleAll();saveLayout();}document.addEventListener("mousemove",onMove);document.addEventListener("mouseup",onUp);});});' +
      'var iframeReady={cur:false,nxt:false};' +
      'window.addEventListener("message",function(e){if(!e.data||e.data.type!=="preview-ready")return;var iframe=null;if(e.source===iframeCur.contentWindow){iframeReady.cur=true;iframe=iframeCur;postPreviewGoto(iframeCur,idx);}else if(e.source===iframeNxt.contentWindow){iframeReady.nxt=true;iframe=iframeNxt;postPreviewGoto(iframeNxt,idx+1<total?idx+1:idx);}if(iframe)rescaleIframe(iframe);});' +
      'function postPreviewGoto(iframe,n){try{iframe.contentWindow.postMessage({type:"preview-goto",idx:n},"*");}catch(err){}}' +
      'var NOTES_KEY=STORAGE_KEY+":notes";var FONT_KEY=STORAGE_KEY+":fontSize";var cardNotes=document.getElementById("card-notes");' +
      'var notesFontSize=18;try{var fs=localStorage.getItem(FONT_KEY);if(fs)notesFontSize=Math.max(12,Math.min(40,parseInt(fs,10)||18));}catch(e){}' +
      'function loadNotesStore(){try{var s=localStorage.getItem(NOTES_KEY);return s?JSON.parse(s):{};}catch(e){return {};}}' +
      'function saveNotesStore(store){try{localStorage.setItem(NOTES_KEY,JSON.stringify(store));}catch(e){}}' +
      'function defaultNotesHtml(n){return slideMeta[n].notes||\'<span class="empty">（暂无逐字稿 · 点击编辑）</span>\';}' +
      'function getNotesHtml(n){var store=loadNotesStore();if(Object.prototype.hasOwnProperty.call(store,String(n)))return store[String(n)];return defaultNotesHtml(n);}' +
      'function saveNotesForIdx(n){var html=notesBody.innerHTML.trim();if(!html)return;var store=loadNotesStore();if(html===defaultNotesHtml(n).trim()){delete store[String(n)];}else{store[String(n)]=html;}saveNotesStore(store);cardNotes.classList.add("is-saving");setTimeout(function(){cardNotes.classList.remove("is-saving");},1200);}' +
      'function showNotes(n){notesBody.innerHTML=getNotesHtml(n);applyFontSize();}' +
      'function applyFontSize(){notesBody.style.fontSize=notesFontSize+"px";document.documentElement.style.setProperty("--notes-font-size",notesFontSize+"px");}' +
      'function changeFontSize(delta){notesFontSize=Math.max(12,Math.min(40,notesFontSize+delta));applyFontSize();try{localStorage.setItem(FONT_KEY,String(notesFontSize));}catch(e){}}' +
      'var saveNotesTimer=null;function scheduleSaveNotes(){clearTimeout(saveNotesTimer);saveNotesTimer=setTimeout(function(){saveNotesForIdx(idx);},400);}' +
      'notesBody.addEventListener("input",scheduleSaveNotes);notesBody.addEventListener("blur",function(){saveNotesForIdx(idx);});notesBody.addEventListener("focus",function(){if(notesBody.querySelector(".empty"))notesBody.innerHTML="";});window.addEventListener("beforeunload",function(){saveNotesForIdx(idx);});' +
      'document.getElementById("font-dec").addEventListener("click",function(e){e.stopPropagation();changeFontSize(-2);});document.getElementById("font-inc").addEventListener("click",function(e){e.stopPropagation();changeFontSize(2);});' +
      'document.querySelectorAll(".font-btn").forEach(function(btn){btn.addEventListener("mousedown",function(e){e.stopPropagation();});});' +
      'function update(n){saveNotesForIdx(idx);n=Math.max(0,Math.min(total-1,n));idx=n;if(iframeReady.cur)postPreviewGoto(iframeCur,n);curMeta.textContent=(n+1)+"/"+total;if(n+1<total){iframeNxt.style.display="";var endEl=document.querySelector("#card-nxt .preview-end");if(endEl)endEl.remove();if(iframeReady.nxt)postPreviewGoto(iframeNxt,n+1);nxtMeta.textContent=(n+2)+"/"+total;}else{iframeNxt.style.display="none";var body=document.querySelector("#card-nxt .pcard-body");if(body&&!body.querySelector(".preview-end")){var end=document.createElement("div");end.className="preview-end";end.textContent="— END —";body.appendChild(end);}nxtMeta.textContent="END";}showNotes(n);timerCount.textContent=(n+1)+" / "+total;}' +
      'var tStart=Date.now();setInterval(function(){var s=Math.floor((Date.now()-tStart)/1000);timerDisplay.textContent=String(Math.floor(s/60)).padStart(2,"0")+":"+String(s%60).padStart(2,"0");},1000);function resetTimer(){tStart=Date.now();timerDisplay.textContent="00:00";}' +
      'if(bc){bc.onmessage=function(e){if(!e.data||e.data.source!=="audience")return;if(e.data.type==="sync")update(e.data.idx);};}' +
      'function go(n){update(n);if(bc)bc.postMessage({type:"go",idx:idx,source:"presenter"});}' +
      'document.getElementById("btn-prev").addEventListener("click",function(){go(idx-1);});' +
      'document.getElementById("btn-next").addEventListener("click",function(){go(idx+1);});' +
      'document.getElementById("btn-reset").addEventListener("click",resetTimer);' +
      'document.getElementById("reset-layout").addEventListener("click",function(){if(confirm("恢复默认卡片布局？")){try{localStorage.removeItem(STORAGE_KEY);}catch(e){}applyLayout(defaultLayout());}});' +
      'document.getElementById("reset-notes").addEventListener("click",function(){if(!confirm("清除所有本地逐字稿修改，恢复为 deck 默认内容？"))return;try{localStorage.removeItem(NOTES_KEY);}catch(e){}showNotes(idx);});' +
      'document.addEventListener("keydown",function(e){if(e.metaKey||e.ctrlKey||e.altKey)return;var editingNotes=document.activeElement===notesBody;switch(e.key){case"[":changeFontSize(-2);e.preventDefault();break;case"]":changeFontSize(2);e.preventDefault();break;case"ArrowRight":case"ArrowDown":case" ":case"PageDown":if(editingNotes)return;go(idx+1);e.preventDefault();break;case"ArrowLeft":case"ArrowUp":case"PageUp":if(editingNotes)return;go(idx-1);e.preventDefault();break;case"Home":if(editingNotes)return;go(0);break;case"End":if(editingNotes)return;go(total-1);break;case"r":case"R":if(editingNotes)return;resetTimer();break;case"Escape":if(editingNotes){notesBody.blur();e.preventDefault();break;}window.close();break;}});' +
      'iframeCur.addEventListener("load",function(){rescaleIframe(iframeCur);});iframeNxt.addEventListener("load",function(){rescaleIframe(iframeNxt);});' +
      'applyLayout(readLayout());iframeCur.src=deckUrl+"?preview="+(idx+1);if(idx+1<total)iframeNxt.src=deckUrl+"?preview="+(idx+2);' +
      'showNotes(idx);curMeta.textContent=(idx+1)+"/"+total;nxtMeta.textContent=(idx+2)+"/"+total;timerCount.textContent=(idx+1)+" / "+total;' +
      '})();<\/script></body></html>';
  }

  function escapeHtml(text) {
    var d = document.createElement('div');
    d.textContent = text == null ? '' : String(text);
    return d.innerHTML;
  }

  /** Overview — canonical spec: timeline-deck/OVERVIEW-MODE.md */
  var OVERVIEW_GRID_VER = 'iframe-v2';

  function initOverview(deck) {
    var overviewEl = null;
    var gridEl = null;
    var overviewOpen = false;
    var thumbsBuilt = false;
    var io = null;
    var resizeObs = null;
    var deckPreviewUrl = location.protocol + '//' + location.host + location.pathname;
    var slideMetaCache = [];

    function deckUrlForPreview(oneBased) {
      return deckPreviewUrl + '?preview=' + oneBased;
    }

    function createShell() {
      if (overviewEl) return;
      overviewEl = document.createElement('div');
      overviewEl.className = 'timeline-overview';
      overviewEl.setAttribute('role', 'dialog');
      overviewEl.setAttribute('aria-modal', 'true');
      overviewEl.setAttribute('aria-label', 'Epoch overview');
      overviewEl.innerHTML =
        '<div class="timeline-overview-hd">' +
          '<span class="timeline-overview-title">Overview · 缩略图全览</span>' +
          '<span class="timeline-overview-hint"><kbd>O</kbd> / <kbd>Esc</kbd> 关闭</span>' +
        '</div>' +
        '<div class="timeline-overview-grid"></div>';
      document.body.appendChild(overviewEl);
      gridEl = overviewEl.querySelector('.timeline-overview-grid');
      overviewEl.addEventListener('click', function (e) {
        if (e.target === overviewEl) close();
      });
    }

    function rescaleThumb(thumb) {
      var wrap = thumb.querySelector('.overview-mini');
      var iframe = wrap && wrap.querySelector('iframe');
      if (!wrap || !iframe) return;
      var cw = wrap.clientWidth;
      var ch = wrap.clientHeight;
      if (!cw || !ch) return;
      var s = Math.min(cw / DESIGN_W, ch / DESIGN_H);
      iframe.style.transform = 'scale(' + s + ')';
      var sw = DESIGN_W * s;
      var sh = DESIGN_H * s;
      iframe.style.left = Math.max(0, (cw - sw) / 2) + 'px';
      iframe.style.top = Math.max(0, (ch - sh) / 2) + 'px';
    }

    function rescaleVisibleThumbs() {
      if (!gridEl) return;
      gridEl.querySelectorAll('.overview-thumb[data-preview-mounted="1"]').forEach(rescaleThumb);
    }

    function mountPreview(thumb) {
      if (thumb.dataset.previewMounted === '1') return;
      var i = parseInt(thumb.dataset.index, 10);
      if (isNaN(i) || i < 0) return;
      thumb.dataset.previewMounted = '1';
      var wrap = thumb.querySelector('.overview-mini');
      if (!wrap || wrap.querySelector('iframe')) return;
      var iframe = document.createElement('iframe');
      iframe.setAttribute('title', 'Preview ' + (i + 1));
      iframe.setAttribute('loading', 'lazy');
      iframe.src = deckUrlForPreview(i + 1);
      iframe.addEventListener('load', function () {
        wrap.classList.add('is-loaded');
        rescaleThumb(thumb);
      });
      wrap.appendChild(iframe);
      requestAnimationFrame(function () {
        requestAnimationFrame(function () {
          rescaleThumb(thumb);
        });
      });
    }

    function eagerMountAroundCurrent() {
      if (!gridEl) return;
      var cur = deck.getNearestIndex();
      var thumbs = gridEl.querySelectorAll('.overview-thumb');
      var from = Math.max(0, cur - 6);
      var to = Math.min(thumbs.length, cur + 18);
      for (var j = from; j < to; j++) {
        mountPreview(thumbs[j]);
      }
    }

    function teardownObserver() {
      if (io) {
        io.disconnect();
        io = null;
      }
      if (resizeObs) {
        resizeObs.disconnect();
        resizeObs = null;
      }
    }

    function setupObserver() {
      teardownObserver();
      if (!gridEl || !overviewEl) return;
      io = new IntersectionObserver(
        function (entries) {
          entries.forEach(function (ent) {
            if (ent.isIntersecting) mountPreview(ent.target);
          });
        },
        { root: gridEl, rootMargin: '240px 0px', threshold: 0.01 }
      );
      gridEl.querySelectorAll('.overview-thumb').forEach(function (t) {
        io.observe(t);
      });
      if (typeof ResizeObserver !== 'undefined') {
        resizeObs = new ResizeObserver(function () {
          rescaleVisibleThumbs();
        });
        resizeObs.observe(gridEl);
      }
    }

    function buildThumbs() {
      createShell();
      slideMetaCache = deck.getSlideMeta();
      gridEl.innerHTML = '';
      gridEl.dataset.overviewVer = OVERVIEW_GRID_VER;
      slideMetaCache.forEach(function (m, i) {
        var card = document.createElement('div');
        card.className = 'overview-thumb';
        card.setAttribute('role', 'button');
        card.setAttribute('tabindex', '0');
        card.dataset.index = String(i);
        var posterTitle = m.title || ('Slide ' + (i + 1));
        var posterYm = posterTitle.split(' · ')[0] || '';
        card.innerHTML =
          '<div class="overview-mini">' +
            '<div class="overview-mini-poster" aria-hidden="true">' +
              '<span class="overview-poster-ym">' + escapeHtml(posterYm) + '</span>' +
              '<span class="overview-poster-title">' + escapeHtml(posterTitle) + '</span>' +
            '</div>' +
          '</div>' +
          '<div class="overview-label">' +
            '<span class="overview-n">' + (i + 1) + '</span>' +
            '<span class="overview-t">' + escapeHtml(posterTitle) + '</span>' +
          '</div>';
        function activate() {
          close();
          deck.goToIndex(i, true, false);
        }
        card.addEventListener('click', activate);
        card.addEventListener('keydown', function (e) {
          if (e.key === 'Enter' || e.key === ' ') {
            e.preventDefault();
            activate();
          }
        });
        gridEl.appendChild(card);
      });
      thumbsBuilt = true;
      setupObserver();
    }

    function highlightCurrent() {
      if (!gridEl) return;
      var cur = deck.getNearestIndex();
      gridEl.querySelectorAll('.overview-thumb').forEach(function (t, i) {
        t.classList.toggle('is-current', i === cur);
      });
      if (!overviewOpen) return;
      var curThumb = gridEl.querySelector('.overview-thumb.is-current');
      if (curThumb) {
        curThumb.scrollIntoView({ block: 'nearest', inline: 'nearest', behavior: 'smooth' });
      }
    }

    function needsOverviewRebuild() {
      return thumbsBuilt && gridEl &&
        gridEl.dataset.overviewVer !== OVERVIEW_GRID_VER;
    }

    function open() {
      if (window.TimelineDialConceptMap && window.TimelineDialConceptMap.isOpen()) {
        window.TimelineDialConceptMap.close();
      }
      if (window.TimelineDialPresenter && window.TimelineDialPresenter.toggleNotes) {
        window.TimelineDialPresenter.toggleNotes(false);
      }
      if (needsOverviewRebuild()) {
        thumbsBuilt = false;
        teardownObserver();
        if (gridEl) {
          gridEl.innerHTML = '';
          delete gridEl.dataset.overviewVer;
        }
      }
      if (!thumbsBuilt) buildThumbs();
      overviewOpen = true;
      overviewEl.classList.add('open');
      document.documentElement.classList.add('timeline-overview-open');
      highlightCurrent();
      requestAnimationFrame(function () {
        eagerMountAroundCurrent();
        rescaleVisibleThumbs();
        requestAnimationFrame(rescaleVisibleThumbs);
      });
    }

    function close() {
      overviewOpen = false;
      if (overviewEl) overviewEl.classList.remove('open');
      document.documentElement.classList.remove('timeline-overview-open');
    }

    function toggle(force) {
      var want = force !== undefined ? force : !overviewOpen;
      if (want) open();
      else close();
    }

    deck.onNavigate(function () {
      if (overviewOpen) highlightCurrent();
    });

    window.addEventListener('resize', function () {
      if (overviewOpen) rescaleVisibleThumbs();
    });

    window.TimelineDialOverview = {
      isOpen: function () { return overviewOpen; },
      open: open,
      close: close,
      toggle: toggle
    };

    return {
      isOpen: function () { return overviewOpen; },
      open: open,
      close: close,
      toggle: toggle
    };
  }

  function initAudienceMode() {
    var deck = window.TimelineDialDeck;
    if (!deck) return;

    var overview = initOverview(deck);
    var conceptMap = null;
    if (typeof window.TimelineDialConceptMapInit === 'function') {
      conceptMap = window.TimelineDialConceptMapInit(deck);
    }

    var ch = channelName();
    var bc = null;
    try {
      bc = new BroadcastChannel(ch);
    } catch (e) { /* ignore */ }

    var presenterWin = null;
    var notesOverlay = document.querySelector('.notes-overlay');
    if (!notesOverlay) {
      notesOverlay = document.createElement('div');
      notesOverlay.className = 'notes-overlay';
      document.body.appendChild(notesOverlay);
    }

    function toggleNotes(force) {
      var open = force !== undefined ? force : !notesOverlay.classList.contains('open');
      notesOverlay.classList.toggle('open', open);
      if (open) {
        var html = deck.getNotesHtml(deck.getNearestIndex());
        notesOverlay.innerHTML = html || '<p class="notes-empty">（暂无逐字稿）</p>';
      }
    }

    function syncNotesDrawer() {
      if (!notesOverlay.classList.contains('open')) return;
      notesOverlay.innerHTML = deck.getNotesHtml(deck.getNearestIndex()) ||
        '<p class="notes-empty">（暂无逐字稿）</p>';
    }

    function openPresenterWindow() {
      if (presenterWin && !presenterWin.closed) {
        /* Keep keyboard on audience — ↑↓ / Space scroll the timeline (see PRESENTER-MODE.md). */
        window.focus();
        return;
      }
      var deckUrl = location.protocol + '//' + location.host + location.pathname;
      var meta = deck.getSlideMeta();
      var html = buildPresenterHTML(deckUrl, meta, meta.length, deck.getNearestIndex(), ch);
      presenterWin = window.open('', 'timeline-dial-presenter', 'width=1280,height=820,menubar=no,toolbar=no');
      if (!presenterWin) {
        alert('请允许弹出窗口以使用演讲者视图');
        return;
      }
      presenterWin.document.open();
      presenterWin.document.write(html);
      presenterWin.document.close();
      /* Popup steals focus by default; return focus so audience ↑↓ / wheel still work. */
      window.focus();
    }

    if (bc) {
      bc.onmessage = function (e) {
        /* BC delivers to all listeners including sender — ignore our own sync echoes. */
        if (!e.data || e.data.source !== 'presenter' || e.data.type !== 'go') return;
        var idx = e.data.idx;
        if (idx === deck.getNearestIndex()) return;
        deck.goToIndex(idx, true, true);
      };
    }

    deck.onNavigate(function (idx, fromRemote) {
      syncNotesDrawer();
      if (!fromRemote && bc) {
        bc.postMessage({ type: 'sync', idx: idx, source: 'audience' });
      }
    });

    document.addEventListener('keydown', function (e) {
      if (e.metaKey || e.ctrlKey || e.altKey) return;
      if (e.target && (e.target.tagName === 'INPUT' || e.target.tagName === 'TEXTAREA')) return;
      if (e.key === 'Escape') {
        if (conceptMap && conceptMap.isOpen()) {
          conceptMap.close();
          e.preventDefault();
        } else if (overview.isOpen()) {
          overview.close();
          e.preventDefault();
        } else {
          toggleNotes(false);
        }
        return;
      }
      if ((conceptMap && conceptMap.isOpen()) || overview.isOpen()) return;
      if (e.key === 's' || e.key === 'S') {
        openPresenterWindow();
        e.preventDefault();
      } else if (e.key === 'n' || e.key === 'N') {
        toggleNotes();
        e.preventDefault();
      } else if (e.key === 'm' || e.key === 'M') {
        if (conceptMap) {
          conceptMap.open();
          e.preventDefault();
        }
      } else if (e.key === 'o' || e.key === 'O') {
        overview.open();
        e.preventDefault();
      }
    });

    window.TimelineDialPresenter = {
      open: openPresenterWindow,
      toggleNotes: toggleNotes,
      toggleOverview: overview.toggle,
      toggleConceptMap: conceptMap ? conceptMap.toggle : function () {}
    };
  }

  function boot() {
    /* epochs-data.json 异步加载 · 须在 timeline-dial-ready 后再切 preview */
    if (getPreviewIdx() >= 0) {
      bootPreviewWhenReady();
      return;
    }
    if (window.TimelineDialDeck) {
      initAudienceMode();
    } else {
      window.addEventListener('timeline-dial-ready', function () {
        initAudienceMode();
      }, { once: true });
    }
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', boot);
  } else {
    boot();
  }
})();
