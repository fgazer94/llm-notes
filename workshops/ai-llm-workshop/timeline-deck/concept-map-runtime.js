/**
 * Concept Map overlay (M / Esc) — force graph + time filter · dblclick → deck
 * Spec: timeline-deck/CONCEPT-MAP-MODE.md
 */
(function () {
  'use strict';

  var GRAPH_URL = '../concept-map/graph.json';
  var VIS_CSS = 'https://unpkg.com/vis-network@9.1.9/styles/vis-network.min.css';
  var VIS_JS = 'https://unpkg.com/vis-network@9.1.9/standalone/umd/vis-network.min.js';

  var EDGE_COLORS = {
    depends_on: '#58a6ff',
    leads_to: '#3fb950',
    parallel: '#d2a8ff',
    part_of: '#8b949e',
    related: '#484f58'
  };

  var graphData = null;
  var graphLoadPromise = null;

  function escapeHtml(text) {
    var d = document.createElement('div');
    d.textContent = text == null ? '' : String(text);
    return d.innerHTML;
  }

  function loadScript(src) {
    return new Promise(function (resolve, reject) {
      if (document.querySelector('script[src="' + src + '"]')) {
        resolve();
        return;
      }
      var s = document.createElement('script');
      s.src = src;
      s.onload = resolve;
      s.onerror = reject;
      document.head.appendChild(s);
    });
  }

  function loadStylesheet(href) {
    return new Promise(function (resolve, reject) {
      var existing = document.querySelector('link[href="' + href + '"]');
      if (existing) {
        resolve();
        return;
      }
      var l = document.createElement('link');
      l.rel = 'stylesheet';
      l.href = href;
      l.onload = function () { resolve(); };
      l.onerror = function () { reject(new Error('CSS load failed: ' + href)); };
      document.head.appendChild(l);
    });
  }

  function fetchGraph() {
    if (graphData) return Promise.resolve(graphData);
    if (graphLoadPromise) return graphLoadPromise;
    graphLoadPromise = fetch(GRAPH_URL)
      .then(function (res) {
        if (!res.ok) throw new Error('graph.json HTTP ' + res.status);
        return res.json();
      })
      .then(function (data) {
        (data.nodes || []).forEach(function (n) {
          if (n.firstSeen == null && n.firstSeenYm) {
            n.firstSeen = parseFloat(String(n.firstSeenYm));
          }
        });
        graphData = data;
        return data;
      });
    return graphLoadPromise;
  }

  function initConceptMap(deck) {
    var mapEl = null;
    var canvasEl = null;
    var sideEl = null;
    var network = null;
    var mapOpen = false;
    var filterYear = 2026;
    var filterPart = 'all';
    var selectedId = null;
    var visNodes = null;
    var visEdges = null;
    var nodeDegree = {};
    var yearInput = null;
    var yearValEl = null;
    var focusDeckTimer = null;

    function createShell() {
      if (mapEl) return;
      mapEl = document.createElement('div');
      mapEl.className = 'timeline-concept-map';
      mapEl.setAttribute('role', 'dialog');
      mapEl.setAttribute('aria-modal', 'true');
      mapEl.setAttribute('aria-label', 'Concept map');
      mapEl.innerHTML =
        '<div class="concept-map-hd">' +
          '<span class="concept-map-title">Concept Map · 概念关系图</span>' +
          '<div class="concept-map-controls">' +
            '<label class="concept-map-year">' +
              '<span>Until</span>' +
              '<input type="range" id="concept-map-year" min="1956" max="2026" step="1" value="2026">' +
              '<span id="concept-map-year-val">2026</span>' +
            '</label>' +
            '<div class="concept-map-parts" id="concept-map-parts">' +
              '<button type="button" data-part="all" class="is-active">All</button>' +
              '<button type="button" data-part="part-0">P0</button>' +
              '<button type="button" data-part="part-1">P1</button>' +
              '<button type="button" data-part="part-2">P2</button>' +
              '<button type="button" data-part="part-3">P3</button>' +
              '<button type="button" data-part="part-4">P4</button>' +
            '</div>' +
            '<input type="search" id="concept-map-search" placeholder="Search concept…" autocomplete="off">' +
          '</div>' +
          '<span class="concept-map-hint"><kbd>M</kbd> 语境聚焦当前页 · <kbd>Esc</kbd> · dblclick → slide</span>' +
        '</div>' +
        '<div class="concept-map-body">' +
          '<div class="concept-map-canvas" id="concept-map-canvas"></div>' +
          '<aside class="concept-map-side" id="concept-map-side">' +
            '<p class="concept-map-side-empty">Click a node for details · 双击有年表页的节点可跳转</p>' +
          '</aside>' +
        '</div>' +
        '<div class="concept-map-legend">' +
          '<span><i class="edge-dep"></i>depends</span>' +
          '<span><i class="edge-lead"></i>leads</span>' +
          '<span><i class="edge-par"></i>parallel</span>' +
          '<span><i class="edge-sub"></i>part of</span>' +
        '</div>';
      document.body.appendChild(mapEl);
      canvasEl = mapEl.querySelector('#concept-map-canvas');
      sideEl = mapEl.querySelector('#concept-map-side');

      yearInput = mapEl.querySelector('#concept-map-year');
      yearValEl = mapEl.querySelector('#concept-map-year-val');
      yearInput.addEventListener('input', function () {
        filterYear = parseInt(yearInput.value, 10);
        yearValEl.textContent = String(filterYear);
        applyVisibility();
        if (selectedId) selectNode(selectedId, true);
      });

      mapEl.querySelector('#concept-map-parts').addEventListener('click', function (e) {
        var btn = e.target.closest('button[data-part]');
        if (!btn) return;
        filterPart = btn.dataset.part;
        mapEl.querySelectorAll('#concept-map-parts button').forEach(function (b) {
          b.classList.toggle('is-active', b === btn);
        });
        applyVisibility();
      });

      mapEl.querySelector('#concept-map-search').addEventListener('keydown', function (e) {
        if (e.key !== 'Enter') return;
        e.preventDefault();
        var q = (e.target.value || '').trim().toLowerCase();
        if (!q || !graphData) return;
        var hit = graphData.nodes.find(function (n) {
          return (n.label || '').toLowerCase().indexOf(q) >= 0 ||
            (n.labelZh || '').toLowerCase().indexOf(q) >= 0 ||
            n.id.indexOf(q) >= 0;
        });
        if (hit && network) {
          selectNode(hit.id, true);
        }
      });

      mapEl.addEventListener('click', function (e) {
        if (e.target === mapEl) close();
      });
    }

    function yearOf(n) {
      if (n.firstSeen != null) return n.firstSeen;
      if (n.firstSeenYm) return parseFloat(String(n.firstSeenYm));
      return null;
    }

    function nodeVisible(n) {
      if (filterPart !== 'all' && n.era !== filterPart) return false;
      var y = yearOf(n);
      if (y != null && y > filterYear + 0.99) return false;
      return true;
    }

    function displayLabel(n) {
      return n.displayLabel || n.label || n.labelZh || n.id;
    }

    /** Short label on canvas; full text in tooltip + side panel */
    function canvasLabel(n) {
      var lab = displayLabel(n);
      if (lab.length > 16) return lab.slice(0, 15) + '…';
      return lab;
    }

    function edgeVisible(e) {
      if (!graphData) return false;
      var a = graphData.nodes.find(function (n) { return n.id === e.from; });
      var b = graphData.nodes.find(function (n) { return n.id === e.to; });
      return a && b && nodeVisible(a) && nodeVisible(b);
    }

    function computeNodeDegrees() {
      var deg = {};
      if (!graphData) return deg;
      graphData.nodes.forEach(function (n) {
        deg[n.id] = 0;
      });
      graphData.edges.forEach(function (e) {
        if (deg[e.from] != null) deg[e.from] += 1;
        if (deg[e.to] != null) deg[e.to] += 1;
      });
      return deg;
    }

    /** Base size from tier; boost by graph degree (hub visibility). */
    function tierSize(n) {
      if (n.tier === 'org') return 26;
      if (n.tier === 'core') return 28;
      if (n.tier === 'key') return 22;
      if (n.tier === 'sub') return 18;
      if (n.anchor) return 24;
      if (n.coverageTier === 'M') return 20;
      if (n.coverageTier === 'S') return 17;
      return 15;
    }

    function nodeSize(n) {
      var base = tierSize(n);
      var d = nodeDegree[n.id] || 0;
      if (d === 0) return Math.max(11, base - 5);
      var boost = Math.min(16, Math.round(5 * Math.log2(d + 1)));
      return base + boost;
    }

    function tierFont(n) {
      var d = nodeDegree[n.id] || 0;
      var base = 13;
      if (n.tier === 'core' || n.anchor) base = 15;
      else if (n.tier === 'key' || n.tier === 'sub') base = 14;
      if (d >= 6) return base + 2;
      if (d >= 3) return base + 1;
      return base;
    }

    function tierColor(n) {
      if (n.tier === 'org') return '#f0883e';
      if (n.tier === 'core') return '#c2fe06';
      if (n.tier === 'key') return '#58a6ff';
      if (n.tier === 'sub') return '#6e7681';
      if (n.coverageTier === 'M') return '#79c0ff';
      if (n.coverageTier === 'S') return '#388bfd';
      return '#484f58';
    }

    function buildVisData() {
      if (!graphData) return;
      nodeDegree = computeNodeDegrees();
      var nodes = graphData.nodes.map(function (n) {
        var hidden = !nodeVisible(n);
        var lab = displayLabel(n);
        var onCanvas = canvasLabel(n);
        var isCore = n.tier === 'core' || n.anchor;
        return {
          id: n.id,
          label: onCanvas,
          title: lab + '\n' +
            (n.labelZh && n.labelZh !== lab ? n.labelZh + '\n' : '') +
            ('连接度 ' + (nodeDegree[n.id] || 0) + '\n') +
            (n.summary || ''),
          size: nodeSize(n),
          shape: 'dot',
          margin: 14,
          color: {
            background: tierColor(n),
            border: isCore ? '#c2fe06' : '#484f58',
            highlight: {
              background: tierColor(n),
              border: '#c2fe06'
            }
          },
          font: {
            color: '#f0f6fc',
            size: tierFont(n),
            face: 'system-ui, sans-serif',
            bold: isCore,
            strokeWidth: 2,
            strokeColor: '#0d1117'
          },
          borderWidth: isCore ? 3 : 2,
          hidden: hidden,
          _raw: n
        };
      });
      var edges = graphData.edges.map(function (e, i) {
        var edgeLabel = '';
        if (e.type === 'depends_on') edgeLabel = '依赖';
        else if (e.type === 'leads_to') edgeLabel = '引出';
        else if (e.type === 'parallel') edgeLabel = '并列';
        else if (e.type === 'part_of') edgeLabel = '子概念';
        return {
          id: 'e' + i,
          from: e.from,
          to: e.to,
          arrows: e.type === 'part_of' ? '' : 'to',
          color: { color: EDGE_COLORS[e.type] || EDGE_COLORS.related, opacity: 0.75 },
          dashes: e.type === 'parallel' || e.type === 'related',
          width: e.type === 'depends_on' || e.type === 'leads_to' ? 2.5 : 1.5,
          hidden: false,
          label: edgeLabel,
          font: { size: 10, color: '#8b949e', strokeWidth: 0 },
          title: (e.label || e.type) + ' (' + e.source + ')',
          _etype: e.type
        };
      });
      visNodes = new vis.DataSet(nodes);
      visEdges = new vis.DataSet(edges);
      applyVisibility();
    }

    function applyVisibility() {
      if (!visNodes || !visEdges || !graphData) return;
      graphData.nodes.forEach(function (n) {
        visNodes.update({ id: n.id, hidden: !nodeVisible(n) });
      });
      graphData.edges.forEach(function (e, i) {
        visEdges.update({ id: 'e' + i, hidden: !edgeVisible(e) });
      });
      highlightCurrentDeck();
    }

    function renderSide(node) {
      if (!node) {
        sideEl.innerHTML = '<p class="concept-map-side-empty">Click a node · 双击跳转年表页</p>';
        return;
      }
      var refs = node.refs || {};
      var deckIdx = refs.deckIndex;
      var edgesHtml = '';
      if (graphData) {
        var related = graphData.edges.filter(function (e) {
          return e.from === node.id || e.to === node.id;
        }).slice(0, 12);
        if (related.length) {
          edgesHtml = '<ul class="concept-map-edges">' + related.map(function (e) {
            var other = e.to === node.id ? e.from : e.to;
            var on = graphData.nodes.find(function (x) { return x.id === other; });
            var lab = on ? displayLabel(on) : other;
            return '<li><span class="etype">' + escapeHtml(e.type) + '</span> ' +
              escapeHtml(lab) + '</li>';
          }).join('') + '</ul>';
        }
      }
      sideEl.innerHTML =
        '<h3>' + escapeHtml(displayLabel(node)) + '</h3>' +
        (node.labelZh && node.labelZh !== displayLabel(node)
          ? '<p class="zh">' + escapeHtml(node.labelZh) + '</p>' : '') +
        (node.firstSeenYm ? '<p class="meta">' + escapeHtml(node.firstSeenYm) +
          (node.era ? ' · ' + escapeHtml(node.era) : '') +
          (node.coverageTier ? ' · ' + escapeHtml(node.coverageTier) : '') + '</p>' : '') +
        (node.summary ? '<p class="sum">' + escapeHtml(node.summary) + '</p>' : '') +
        edgesHtml +
        (deckIdx != null
          ? '<p class="jump-hint">Double-click to open slide ' + (deckIdx + 1) + '</p>'
          : '<p class="jump-hint muted">No dedicated timeline slide · 无年表专页</p>');
    }

    function tierRank(n) {
      if (n.tier === 'core' || n.anchor) return 0;
      if (n.tier === 'key' || n.tier === 'sub') return 1;
      return 2;
    }

    function resolveAnchorNode(deckIndex) {
      if (!graphData) return null;
      var meta = deck.getEpochAt ? deck.getEpochAt(deckIndex) : null;
      var epochId = meta && meta.id;
      var nodes = graphData.nodes;

      if (epochId) {
        var primary = nodes.find(function (n) {
          return n.deckAnchor === 'primary' && n.deckId === epochId;
        });
        if (primary) return primary;
        var byId = nodes.find(function (n) { return n.id === epochId; });
        if (byId) return byId;
      }

      var idxHits = nodes.filter(function (n) {
        return n.refs && n.refs.deckIndex === deckIndex;
      });
      if (!idxHits.length) return null;
      idxHits.sort(function (a, b) {
        var ra = tierRank(a);
        var rb = tierRank(b);
        if (ra !== rb) return ra - rb;
        if (a.deckAnchor === 'primary') return -1;
        if (b.deckAnchor === 'primary') return 1;
        return 0;
      });
      return idxHits[0];
    }

    function syncYearFilterForNode(node) {
      if (!yearInput || !node) return;
      var y = yearOf(node);
      if (y == null) return;
      var until = Math.min(2026, Math.max(1956, Math.ceil(y)));
      if (until < filterYear) {
        filterYear = until;
        yearInput.value = String(until);
        yearValEl.textContent = String(until);
        applyVisibility();
      }
    }

    function focusNodeContext(id, animate) {
      if (!network || !visNodes) return;
      var raw = graphData.nodes.find(function (n) { return n.id === id; });
      if (!raw || !nodeVisible(raw)) return;
      selectNode(id, false);
      var neighborIds = network.getConnectedNodes(id);
      var fitSet = [id].concat(neighborIds);
      try {
        network.fit({
          nodes: fitSet,
          animation: animate !== false
            ? { duration: 480, easingFunction: 'easeInOutQuad' }
            : false
        });
      } catch (err) {
        network.focus(id, {
          scale: 1.35,
          animation: animate !== false
            ? { duration: 480, easingFunction: 'easeInOutQuad' }
            : false
        });
      }
    }

    function focusDeckContext(deckIndex, animate) {
      if (!mapOpen || !network || !graphData) return;
      var hit = resolveAnchorNode(deckIndex);
      if (!hit) {
        sideEl.innerHTML = '<p class="concept-map-side-empty">No graph anchor for this slide · 本页暂无图谱锚点</p>';
        return;
      }
      syncYearFilterForNode(hit);
      if (!nodeVisible(hit)) {
        applyVisibility();
      }
      focusNodeContext(hit.id, animate);
    }

    function scheduleFocusDeck(deckIndex, animate) {
      if (focusDeckTimer) clearTimeout(focusDeckTimer);
      focusDeckTimer = setTimeout(function () {
        focusDeckTimer = null;
        focusDeckContext(deckIndex, animate);
      }, animate === false ? 0 : 120);
    }

    function selectNode(id, focus) {
      selectedId = id;
      if (!visNodes || !network) return;
      network.selectNodes([id]);
      if (focus) {
        focusNodeContext(id, true);
        return;
      }
      var raw = graphData.nodes.find(function (n) { return n.id === id; });
      renderSide(raw || null);
    }

    function highlightCurrentDeck(animate) {
      scheduleFocusDeck(deck.getNearestIndex(), animate !== false);
    }

    function jumpToDeck(node) {
      var idx = node && node.refs && node.refs.deckIndex;
      if (idx == null || idx < 0) return false;
      close();
      deck.goToIndex(idx, true, false);
      return true;
    }

    function mountNetwork() {
      if (network) {
        network.redraw();
        highlightCurrentDeck(false);
        return Promise.resolve();
      }
      return fetchGraph()
        .then(function () {
          return loadStylesheet(VIS_CSS).then(function () {
            return loadScript(VIS_JS);
          });
        })
        .then(function () {
          if (typeof vis === 'undefined') {
            throw new Error('vis-network failed to load (check network / CDN)');
          }
          buildVisData();
          var options = {
            layout: { improvedLayout: true },
            physics: {
              enabled: true,
              stabilization: { iterations: 160 },
              barnesHut: {
                gravitationalConstant: -22000,
                springLength: 260,
                springConstant: 0.04,
                avoidOverlap: 0.35
              }
            },
            nodes: { scaling: { min: 16, max: 48 } },
            interaction: {
              hover: true,
              tooltipDelay: 120,
              multiselect: false,
              navigationButtons: false,
              keyboard: { enabled: false }
            },
            edges: { smooth: { type: 'dynamic' } }
          };
          network = new vis.Network(
            canvasEl,
            { nodes: visNodes, edges: visEdges },
            options
          );
          network.on('click', function (params) {
            if (params.nodes.length) selectNode(params.nodes[0], false);
          });
          network.on('doubleClick', function (params) {
            if (!params.nodes.length) return;
            var raw = graphData.nodes.find(function (n) {
              return n.id === params.nodes[0];
            });
            jumpToDeck(raw);
          });
          network.once('stabilizationIterationsDone', function () {
            network.setOptions({ physics: { enabled: true } });
            highlightCurrentDeck(true);
          });
        });
    }

    function open() {
      if (window.TimelineDialOverview && window.TimelineDialOverview.isOpen()) {
        window.TimelineDialOverview.close();
      }
      if (window.TimelineDialPresenter && window.TimelineDialPresenter.toggleNotes) {
        window.TimelineDialPresenter.toggleNotes(false);
      }
      createShell();
      mapOpen = true;
      mapEl.classList.add('open');
      document.documentElement.classList.add('timeline-concept-map-open');
      mountNetwork().catch(function (err) {
        sideEl.innerHTML = '<p class="concept-map-err">Failed to load map: ' +
          escapeHtml(err.message) + '</p>';
      });
    }

    function close() {
      mapOpen = false;
      if (mapEl) mapEl.classList.remove('open');
      document.documentElement.classList.remove('timeline-concept-map-open');
    }

    function toggle(force) {
      var want = force !== undefined ? force : !mapOpen;
      if (want) open();
      else close();
    }

    deck.onNavigate(function () {
      if (mapOpen) highlightCurrentDeck();
    });

    window.TimelineDialConceptMap = {
      isOpen: function () { return mapOpen; },
      open: open,
      close: close,
      toggle: toggle
    };

    return window.TimelineDialConceptMap;
  }

  window.TimelineDialConceptMapInit = initConceptMap;
})();
