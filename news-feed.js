/* お知らせ。管理画面（統合管理画面の「お知らせ管理」）で公開したものを読んで出す。
   読めないときは、ページに書いてある前からのお知らせを、そのまま残す。 */
(function () {
  "use strict";
  var top = document.getElementById("newsTop"), list = document.getElementById("newsList");
  if (!top && !list) return;
  function el(tag, cls, text) { var n = document.createElement(tag); if (cls) n.className = cls; if (text) n.textContent = text; return n; }
  function link(row, cls) { var a = el("a", cls); a.href = "/news/" + encodeURIComponent(row.id); return a; }
  function chip(row) { var c = el("span", "chip", row.categoryLabel); c.dataset.cat = row.category; return c; }

  function drawTop(rows) {
    var box = document.createDocumentFragment();
    rows.slice(0, 5).forEach(function (r) { var a = link(r); a.appendChild(chip(r)); a.appendChild(document.createTextNode(r.title)); box.appendChild(a); });
    if (rows.length > 5) { var m = el("a", "news-more", "お知らせをすべて見る →"); m.href = "news.html"; box.appendChild(m); }
    top.replaceChildren(box);
  }
  function card(r) {
    var a = link(r, "news-card" + (r.image ? " has-img" : "")), d = el("div"), m = el("p", "news-meta");
    m.appendChild(chip(r)); if (r.date) m.appendChild(el("time", "", r.date)); if (r.pinned) m.appendChild(el("span", "", "固定"));
    (r.services || []).forEach(function (s) { m.appendChild(el("span", "news-service", s.label)); });
    d.appendChild(m); d.appendChild(el("h2", "", r.title)); d.appendChild(el("p", "", r.excerpt)); a.appendChild(d);
    if (r.image) { var i = el("img"); i.src = r.image.url; i.alt = r.image.alt || ""; i.loading = "lazy"; a.appendChild(i); }
    return a;
  }
  function drawList(data) {
    var rows = data.rows, q = new URLSearchParams(location.search), now = { cat: q.get("cat") || "", svc: q.get("svc") || "" };
    var out = el("div"), bars = el("div");
    function has(k, v) { return rows.some(function (r) { return k === "cat" ? r.category === v : r.services.some(function (s) { return s.id === v; }); }); }
    function bar(k, all, table) {
      var b = el("div", "news-filter " + k); b.setAttribute("role", "group"); b.setAttribute("aria-label", all);
      [["", all]].concat(Object.entries(table).filter(function (t) { return has(k, t[0]); })).forEach(function (t) {
        var x = el("button", "", t[1]); x.type = "button"; x.setAttribute("aria-pressed", String(now[k] === t[0]));
        x.onclick = function () { now[k] = t[0]; b.querySelectorAll("button").forEach(function (y) { y.setAttribute("aria-pressed", String(y === x)); });
          var p = new URLSearchParams(); if (now.cat) p.set("cat", now.cat); if (now.svc) p.set("svc", now.svc); history.replaceState(null, "", location.pathname + (String(p) ? "?" + p : "")); show(); };
        b.appendChild(x);
      });
      bars.appendChild(b);
    }
    function show() {
      var on = rows.filter(function (r) { return (!now.cat || r.category === now.cat) && (!now.svc || r.services.some(function (s) { return s.id === now.svc; })); });
      out.replaceChildren.apply(out, on.length ? on.map(card) : [el("p", "", "この組み合わせのお知らせは、まだありません。")]);
    }
    bar("cat", "すべて", data.categories); bar("svc", "すべての事業", data.services);
    show(); list.replaceChildren(bars, out);
  }
  fetch("/api/site-news", { credentials: "omit" }).then(function (r) { if (!r.ok) throw new Error("NEWS"); return r.json(); }).then(function (d) {
    if (!d || !Array.isArray(d.rows) || !d.rows.length) return;
    if (top) drawTop(d.rows);
    // 前からのアドレス（news.html#phase など）で来た人は、その記事へ
    if (list) { var h = location.hash.slice(1); if (h && d.rows.some(function (r) { return r.id === h; })) return location.replace("/news/" + h); drawList(d); }
  }).catch(function () {});
})();
