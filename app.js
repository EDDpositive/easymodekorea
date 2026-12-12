/* EasyModeKorea app shell: offline, install, save, share, notices. Shared by every page. */
(function () {
  "use strict";
  var E = window.EMK || { lang: "en", up: "", t: {} }, T = E.t, d = document;
  function get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function set(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  function list(k) { try { var a = JSON.parse(get(k) || "[]"); return Array.isArray(a) ? a : []; } catch (e) { return []; } }
  function count(path, title) { try { if (window.goatcounter && window.goatcounter.count) window.goatcounter.count({ path: path, title: title, event: true }); } catch (e) {} }
  function mk(tag, cls, text) { var n = d.createElement(tag); if (cls) n.className = cls; if (text) n.textContent = text; return n; }
  var standalone = !!((window.matchMedia && matchMedia("(display-mode: standalone)").matches) || navigator.standalone === true);
  /* Saved trip data (food card, stay address, places, saved guides, dates) has to last until the trip. Once some exists, ask the
     browser once, whatever it answers, to keep this site's storage instead of clearing it when space runs low. No prompt in Chrome or Safari; Firefox may ask.
     shortcut: never asked again, even in the installed app later; ask again there if the persist count stays near zero. */
  try {
    if (navigator.storage && navigator.storage.persist && !get("emk-persist") && ["emk-food", "emk-addr", "emk-places", "emk-saved", "emk-trip"].some(function (k) { return get(k); })) {
      set("emk-persist", "1");
      navigator.storage.persist().then(function (ok) { if (ok) count("persist", "storage kept"); }, function () {});
    }
  } catch (e) {}
  if (standalone) d.documentElement.classList.add("app");
  try { sessionStorage.setItem("emk-go", "1"); } catch (e) {}

  /* One small notice above the tabs. */
  var note = null, noteTimer = 0;
  function toast(text, actText, act, ms) {
    if (!note) { note = mk("div", "toast app-toast"); note.setAttribute("role", "status"); d.body.appendChild(note); }
    note.textContent = text;
    if (actText) { var b = mk("button", "", actText); b.type = "button"; b.addEventListener("click", act); note.appendChild(b); }
    note.hidden = false; clearTimeout(noteTimer);
    if (ms !== 0) noteTimer = setTimeout(function () { note.hidden = true; }, ms || 2600);
  }
  window.emkToast = toast;

  /* Offline: a strip above the tabs for as long as there is no connection. */
  var strip = null;
  function net() {
    var off = !navigator.onLine; d.documentElement.classList.toggle("offline", off);
    if (off && !strip) { strip = mk("div", "net-strip", T.offline); strip.setAttribute("role", "status"); d.body.appendChild(strip); }
    if (strip) strip.hidden = !off;
  }
  addEventListener("offline", net); addEventListener("online", net); net();
  /* Sent here by the offline worker when a page that is not on the phone was asked for without a connection. */
  if (location.hash === "#offline-miss") {
    toast(T.miss, null, null, 8000);
    try { history.replaceState(null, "", location.pathname + location.search); } catch (e) {}
  }

  /* A tap through to a Korean government site (K-ETA, e-Arrival Card, embassies, tourism) counts as go/<site>: the reader acts on the official source. */
  d.addEventListener("click", function (ev) {
    var a = ev.target.closest && ev.target.closest('a[href*=".go.kr"]'); if (!a) return;
    try { var h = new URL(a.href).hostname.replace(/^www\./, ""); if (/(^|\.)go\.kr$/.test(h)) count("go/" + h, "official site"); } catch (e) {}
  });
  /* A clear mark on any page that is saved on this phone (not on the home screen, which says so in its own words). */
  function markOffline() {
    if (!window.caches || d.querySelector(".off-ok") || d.getElementById("jump")) return;
    caches.match(location.origin + location.pathname).then(function (r) {
      var h = d.querySelector(".hero .hero-title") || d.querySelector(".hero .wrap"); if (!r || !h || d.querySelector(".off-ok")) return;
      h.appendChild(mk("p", "off-ok", "\u2713 " + T.off_ok));
    }).catch(function () {});
  }
  markOffline();
  /* A tap on a call button the site builds (public numbers on Help, trouble steps, Refused?) counts as help done. Only these classes,
     so a number the reader saved never reaches the counter. The SOS buttons (.sos-call) count their own. */
  d.addEventListener("click", function (ev) {
    var a = ev.target.closest && ev.target.closest('a.call[href^="tel:"], a.call-btn[href^="tel:"]'); if (!a) return;
    var n = a.getAttribute("href").slice(4).replace("+82-2-", ""); count("call/" + n, "call " + n);
  });
  /* Offline copy of the site, and a notice when the page on screen has a newer version. */
  if ("serviceWorker" in navigator) {
    var reg = function () { navigator.serviceWorker.register(E.up + "sw.js?l=" + E.lang).catch(function () {}); };
    if (d.readyState === "complete") reg(); else addEventListener("load", reg);
    navigator.serviceWorker.addEventListener("message", function (ev) {
      if (!ev.data) return;
      if (ev.data.t === "upd" && ev.data.p === location.pathname) toast(T.update, T.refresh, function () { location.reload(); }, 12000);
      /* First visit: say once that the guides are now on the phone. */
      if (ev.data.t === "ready") { markOffline(); if (!get("emk-ready")) { set("emk-ready", "1"); toast(T.ready, null, null, 6000); } }
    });
  }
  /* Opening the stay address or a saved place in Naver Map or KakaoMap counts as help done. Only the map's name is sent, never the place.
     Find nearby (.near-a) counts its own near/<word>. */
  d.addEventListener("click", function (ev) {
    var a = ev.target.closest && ev.target.closest('a[href^="https://map.naver.com/p/search/"], a[href^="https://map.kakao.com/link/search/"]'); if (!a || a.classList.contains("near-a")) return;
    count(a.href.indexOf("map.kakao.com") > 0 ? "map/kakao" : "map/naver", "open in map");
  });

  /* Install prompt: shown after the visitor has looked around, never inside the installed app. */
  var deferred = null, bar = null;
  function askInstall() { if (!deferred) return; var p = deferred; deferred = null; hideBar(); p.prompt(); count("install", "install"); }
  function hideBar() { if (bar) { bar.remove(); bar = null; } }
  function showBar() {
    if (bar || !deferred || standalone) return;
    if (Date.now() - Number(get("emk-install-no") || 0) < 14 * 864e5) return;
    bar = mk("div", "install-bar"); bar.setAttribute("role", "region"); bar.setAttribute("aria-label", T.install_btn);
    var go = mk("button", "btn", T.install_btn), no = mk("button", "x", "\u2715"); go.type = no.type = "button"; no.setAttribute("aria-label", T.later);
    go.addEventListener("click", askInstall);
    no.addEventListener("click", function () { set("emk-install-no", String(Date.now())); hideBar(); });
    bar.appendChild(mk("span", "", T.install)); bar.appendChild(go); bar.appendChild(no); d.body.appendChild(bar);
  }
  var views = 0; try { views = Number(sessionStorage.getItem("emk-pv") || 0) + 1; sessionStorage.setItem("emk-pv", String(views)); } catch (e) {}
  addEventListener("beforeinstallprompt", function (ev) {
    ev.preventDefault(); deferred = ev;
    d.dispatchEvent(new CustomEvent("emk-installable"));
    if (views >= 2) showBar(); else setTimeout(showBar, 20000);
  });
  addEventListener("appinstalled", function () { deferred = null; hideBar(); count("installed", "installed"); });
  window.emkInstall = { ready: function () { return !!deferred; }, ask: askInstall, standalone: standalone };

  /* Play app only (it opens with an android-app:// referrer): after use on three different days, ask once for a rating, then never again.
     The text lives here, not in each page, so adding it does not change any page. */
  var RATE = { en: ["Is EasyMode helping your trip? A rating on Google Play helps other travellers find it.", "Rate"],
    ja: ["EasyModeは旅に役立っていますか?Google Playの評価が、ほかの旅行者の助けになります。", "評価する"],
    "zh-tw": ["EasyMode對你的旅行有幫助嗎?在Google Play評分,能幫其他旅客找到它。", "評分"],
    "zh-cn": ["EasyMode对你的旅行有帮助吗?在Google Play评分,能帮其他旅客找到它。", "评分"],
    vi: ["EasyMode có giúp ích cho chuyến đi của bạn? Đánh giá trên Google Play giúp người khác tìm thấy ứng dụng.", "Đánh giá"] };
  try {
    if (/^android-app:\/\/com\.easymodekorea\.app/.test(d.referrer)) set("emk-play", "1");
    if (get("emk-play") && !get("emk-rated")) {
      var now = new Date(), day = now.getFullYear() + "-" + (now.getMonth() + 1) + "-" + now.getDate(), days = list("emk-days");  /* the phone's own date, not UTC */
      if (days.indexOf(day) < 0) { days.push(day); set("emk-days", JSON.stringify(days.slice(-3))); }
      if (days.length >= 3) setTimeout(function () { var r = RATE[E.lang] || RATE.en; set("emk-rated", "1");
        toast(r[0], r[1], function () { rate("toast"); }, 15000); }, 3000);
    }
    /* My trip > This app keeps a rating button for later (Play app only). */
    var ia = d.getElementById("app-install");
    if (get("emk-play") && ia) { var rb = mk("button", "btn ghost", "★ " + (RATE[E.lang] || RATE.en)[1] + " (Google Play)"); rb.type = "button"; rb.id = "app-rate";
      rb.addEventListener("click", function () { set("emk-rated", "1"); rate("my trip"); }); ia.parentNode.insertBefore(rb, ia.nextSibling); }
  } catch (e) {}
  function rate(from) { count("rate", "rate on play: " + from); location.href = "market://details?id=com.easymodekorea.app"; }

  /* Language: remember the choice, close the menu on an outside tap, suggest the reader's language once. */
  var menu = d.querySelector(".lang-menu");
  d.querySelectorAll(".langs a[data-l]").forEach(function (a) { a.addEventListener("click", function () { set("emk-lang", a.getAttribute("data-l")); }); });
  if (menu) d.addEventListener("click", function (ev) { if (menu.open && !menu.contains(ev.target)) menu.open = false; });
  (function () {
    if (get("wik-lang-dismiss") || get("emk-lang")) return;
    var w = (navigator.language || "").toLowerCase();
    var want = w.indexOf("ja") === 0 ? "ja" : /^zh-(tw|hk|mo|hant)/.test(w) ? "zh-tw" : w.indexOf("zh") === 0 ? "zh-cn" : w.indexOf("vi") === 0 ? "vi" : w.indexOf("en") === 0 ? "en" : "";
    if (!want || want === E.lang) return;
    var a = d.querySelector('.langs a[data-l="' + want + '"]'), hero = d.querySelector(".hero");
    /* The installed app always starts on the English home, so its first run goes straight to the phone's language
       (remembered, so later launches open there at once; the language menu still switches back). */
    if (a && standalone && want !== "en") { set("emk-lang", want); location.replace(a.getAttribute("href") + location.search + location.hash); return; }  /* keeps a shared place (?text=) and a shortcut's #part */
    if (d.getElementById("lang-suggest") || !a || !hero) return;
    var wrap = mk("div", "wrap pre"), b = mk("div", "banner");
    var go = mk("a", "btn alt", T["switch"]); go.href = a.getAttribute("href");
    go.addEventListener("click", function () { set("emk-lang", want); });
    var no = mk("button", "linkbtn", T.dismiss); no.type = "button";
    no.addEventListener("click", function () { set("wik-lang-dismiss", "1"); wrap.remove(); });
    b.appendChild(mk("span", "", T.suggest.replace("{l}", a.textContent))); b.appendChild(go); b.appendChild(no);
    wrap.appendChild(b); hero.insertAdjacentElement("afterend", wrap);
  })();

  /* After the Korea Ready check, its entry on any page shows the score kept on this phone. */
  (function () {
    var sc = null; try { sc = JSON.parse(get("emk-rc-score") || "null"); } catch (e) {}
    if (!sc || !sc.n) return;
    d.querySelectorAll(".ready-cta").forEach(function (a) {
      var sub = a.querySelector(".ready-sub"); a.classList.add("done");
      if (sub) sub.textContent = String(a.getAttribute("data-continue")).replace("{d}", sc.d).replace("{n}", sc.n);
      var nx = a.querySelector(".ready-next");
      if (nx && sc.next && sc.lang === a.getAttribute("data-lang")) { nx.textContent = String(a.getAttribute("data-next")).replace("{t}", sc.next); nx.hidden = false; }
    });
  })();

  /* Save and share on guide pages. Saved guides and recent guides are lists of slugs kept on this phone. */
  var sv = d.getElementById("save-btn"), sh = d.getElementById("share-btn");
  if (E.guide) {
    var rec = list("emk-recent").filter(function (s) { return s !== E.guide; }); rec.unshift(E.guide); set("emk-recent", JSON.stringify(rec.slice(0, 6)));
  }
  if (sv && E.guide) {
    var paint = function () { var on = list("emk-saved").indexOf(E.guide) >= 0; sv.setAttribute("aria-pressed", String(on)); sv.querySelector("span").textContent = on ? T.saved : T.save; return on; };
    sv.addEventListener("click", function () {
      var s = list("emk-saved"), i = s.indexOf(E.guide);
      if (i >= 0) s.splice(i, 1); else { s.unshift(E.guide); count("save/" + E.guide, "save guide"); }
      set("emk-saved", JSON.stringify(s.slice(0, 40))); toast(paint() ? T.saved_toast : T.unsaved_toast);
    });
    paint();
  }
  if (sh) sh.addEventListener("click", function () {
    var c = d.querySelector('link[rel="canonical"]'), url = c ? c.href : location.href, title = d.title;
    if (location.hostname !== "easymodekorea.com") url = location.href.split("#")[0];
    else url += "?ref=share";  /* GoatCounter reads ?ref= as where the visit came from: shared links count apart from search */
    var copied = function () { toast(T.link_copied); };
    if (navigator.share) { navigator.share({ title: title, url: url }).catch(function () {}); }
    else if (navigator.clipboard && navigator.clipboard.writeText) { navigator.clipboard.writeText(url).then(copied, function () {}); }
    count("share" + location.pathname, "share");
  });
  /* Dated facts expire on the phone, so an old offline copy never shows a passed date: a step is hidden after its
     last day (data-until) and an ended event says so (data-after). The day is the phone's own date. */
  window.emkDated = function () {
    var day = new Date(Date.now() - new Date().getTimezoneOffset() * 6e4).toISOString().slice(0, 10);
    [].forEach.call(d.querySelectorAll("[data-until]"), function (n) { n.hidden = day > n.getAttribute("data-until"); });
    [].forEach.call(d.querySelectorAll("[data-after]"), function (n) { n.hidden = day <= n.getAttribute("data-after"); });
  };
  window.emkDated();
})();
