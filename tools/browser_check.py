"""Checks the built site in a real (headless) browser at phone size.

Run from the repo root after a build:  python tools/browser_check.py
It starts its own local server, then checks:
  1. the browser finds no reason the site can't be installed as an app,
  2. every page fits a 375px screen and has the bottom tabs and the shared script,
  3. with the server switched off, saved pages still open (true offline test),
  4. opened as an installed app, pages run in app mode and start in the language chosen last time,
  5. tap sizes, the Back button on a full-screen card, and the offline notices.
Exit code 0 means every check passed.
"""
import json, os, re, sys, time, urllib.parse

sys.path.insert(0, os.path.dirname(__file__))
import cdp  # noqa: E402
import text_density as TD  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FAILS = []


def check(ok, label, detail=""):
    print(("PASS  " if ok else "FAIL  ") + label + (f"  ({detail})" if detail and not ok else ""))
    if not ok: FAILS.append(label)


SWEEP = """(async () => {
  const pages = %s, out = {overflow: [], noTabs: [], noApp: []};
  const one = p => new Promise(res => { const f = document.createElement('iframe');
    f.style.cssText = 'position:fixed;left:-9999px;top:0;width:375px;height:812px;border:0';
    f.onload = () => setTimeout(() => { try { const d = f.contentDocument, w = f.contentWindow;
      if (d.documentElement.scrollWidth > 375) out.overflow.push(p);
      if (p !== 'hosts.html') { if (d.querySelectorAll('.tabbar a').length !== 4) out.noTabs.push(p); if (!w.emkToast) out.noApp.push(p); }
    } catch (e) { out.noApp.push(p + ' ' + e.message); } f.remove(); res(); }, 250);
    f.src = '/' + (p === './' ? '' : p); document.body.append(f); });
  let i = 0; await Promise.all(Array.from({length: 8}, async () => { while (i < pages.length) await one(pages[i++]); }));
  /* A page that failed while eight were loading at once gets a second look on its own. */
  const again = [...new Set([...out.overflow, ...out.noTabs, ...out.noApp.map(s => s.split(' ')[0])])];
  out.overflow = []; out.noTabs = []; out.noApp = [];
  for (const p of again) await one(p);
  return out; })()"""


# Things people tap with a thumb must be at least 44px tall (28차; links inside a sentence are exempt).
TAPS = """(() => {
  const vis = e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && !e.closest('[hidden]') && !e.closest('details:not([open]) > :not(summary)'); };
  return [...document.querySelectorAll('.tabbar a, .jump a, .sit-links a, .glist a, .sayrow button, a.call, .act, .icon-btn, .lang-menu > summary, .btn, .chip, .opt-big, .ready-cta, .rd-app > summary, .steps summary, .flow-steps summary, '
      + '.mo, .mo-row, .sos-call, .sos-find, .sos-more summary, .tg, .seg a, .rf-g a, .rf-crumb, .dy-t, .dy-bell, .dg > summary, .mc-more summary, .all-row, .fold > summary, .near-a, .ans, .stamp a, .stamp .linkbtn, .trust-line a, #setup-now .linkbtn, #show-all, .setbar .btn, .foot nav a')]
    .filter(vis).map(e => ({t: (e.innerText || e.getAttribute('aria-label') || e.className).trim().slice(0, 24), h: Math.round(e.getBoundingClientRect().height)})).filter(x => x.h < 44);
})()"""


# 33차: the daily Seoul price game. Scoring rules, then a full round played by taps.
WON_PTS = [[10000, 10000, 100], [5000, 10000, 50], [20000, 10000, 50], [0, 10000, 0], [0, 0, 100], [1000, 0, 60], [5000, 0, 0]]
WON_RUN = """(async () => { const $ = s => document.querySelector(s), sleep = t => new Promise(r => setTimeout(r, t)), out = {seen: [], small: [], wide: 0};
  const tap = n => $('[data-add="' + n + '"]').click();
  const look = () => { if (document.documentElement.scrollWidth > innerWidth) out.wide++;
    for (const e of document.querySelectorAll('header a, header summary, #game button, #game a, #game summary, footer a, footer button, details.b > summary')) { const r = e.getBoundingClientRect(); if (r.width && !e.closest('details:not([open]) > :not(summary)') && !e.closest('.so') && r.height < 43.5) out.small.push(e.className + ' ' + e.textContent.slice(0, 16) + ' ' + Math.round(r.height)); } };
  const q = WAD.setOf(WAD.today());
  for (let i = 0; i < 5; i++) {
    for (const n of [10000, 1000, 1000, 500]) tap(n);
    $('[data-back="1000"]').click(); out.sum = $('#out').textContent.replace(/\\D/g, ''); look();
    $('#pay').click(); await sleep(60); look();
    out.seen.push(WAD.pts(11500, q[i].p) + '=' + $('.sc b').textContent, document.querySelectorAll('.so a[href^="https://"]').length > 0);
    await sleep(750); out.seen.push($('#rp').textContent.replace(/\\D/g, '') === String(q[i].p) || q[i].p === 0);
    $('#next').click(); }
  look(); const want = Math.round(q.reduce((a, x) => a + WAD.pts(11500, x.p), 0) / 5);
  out.board = document.querySelectorAll('.rl li').length; out.score = parseInt($('.big').textContent) === want; out.want = want;
  out.bill = q[4].l.length > 1 && q[4].l.reduce((a, x) => a + x[0], 0) > 1;
  out.kept = JSON.parse(localStorage.getItem('wad1')).d[WAD.today()].g.length; out.text = WAD.text();
  const c = await WAD.paint(), d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data, set = new Set(); for (let i = 0; i < d.length; i += 4004) set.add(d[i] + ',' + d[i + 1] + ',' + d[i + 2]);
  out.pic = c.width + 'x' + c.height + ' ' + (set.size > 4); $('#pic').click(); await sleep(900); out.img = !!$('#pvb img') && $('#pvb img').naturalHeight; look();
  return out; })()"""


# The same game opened some days after day 1 (a late publication, or a first visit later on): earlier days, yesterday's answers, the count of days in a row.
WON_SHIFT = "(() => { const R = Date, off = %d * 864e5; class D extends R { constructor(...a) { a.length ? super(...a) : super(R.now() + off); } static now() { return R.now() + off; } } window.Date = D; })()"
WON_LATE = """(async () => { const sleep = t => new Promise(r => setTimeout(r, t)), t = WAD.today(), bad = [], all = s => [...document.querySelectorAll(s)], txt = () => document.getElementById('game').textContent;
  for (let d = 1; d <= t; d++) { const q = WAD.setOf(d); if (q.length !== 5 || q.some(x => !Number.isInteger(x.p) || x.p < 0 || !x.l.length)) bad.push('set ' + d); }
  const pays = () => document.getElementById('pay'), play = async () => { for (let i = 0; i < 5; i++) { document.querySelector('[data-add="10000"]').click(); pays().click(); await sleep(20); document.getElementById('next').click(); } };
  await play();
  const n = all('.ar button').length, y = all('.yl li').length, look = w => { if (/NaN|undefined|Invalid/.test(txt())) bad.push(w); };
  look('today'); const tm = all('.tm').length, row = all('.stats b').map(x => x.textContent).join(), days = all('.ar button').map(x => x.dataset.day);
  for (const d of days.slice(1).filter((x, i, l) => i < 2 || i > l.length - 3)) { location.hash = '#' + d; await sleep(40); look('#' + d); if (!pays()) bad.push('not open ' + d); else { await play(); look('done #' + d); } }
  const row2 = all('.stats b').map(x => x.textContent).join(); location.hash = '#' + (t + 1); await sleep(40); if (txt().includes('#' + (t + 1) + ' ')) bad.push('tomorrow opens');
  return {t, n, y, tm, row: row.split(',').slice(0, 2).join(), streak: row2.split(',')[0], bad}; })()"""


# Korea Ready check, answered by taps alone: no Korean number, (Android when asked), phone wallet only, Incheon, Busan, a food rule, dates.
READY_RUN = """(() => { const o = () => [...document.querySelectorAll('#rd-opts .opt-big')], n = () => document.getElementById('rd-next'); let taps = 0;
  const tap = e => { e.click(); taps++; };
  tap(o()[0]);
  if (document.getElementById('rd-qh').textContent === JSON.parse(document.getElementById('ready-data').textContent).q2) tap(o()[1]);
  tap(o()[1]); tap(o()[0]); tap(o()[0]); tap(n()); tap(o()[0]);
  document.getElementById('rd-from').value = '2027-02-05'; document.getElementById('rd-to').value = '2027-02-12'; tap(n());
  return taps; })()"""


# Japan tax refund page: [receipt, day of leaving Japan] and what the official rules say (state, deadline, tax back in yen).
JP_RULES = """(() => [[{d:'2026-11-01',st:'all',a:11000},''],[{d:'2026-11-01',st:'all'},'2027-01-30'],[{d:'2026-11-01',st:'all'},'2027-01-31'],[{d:'2026-10-31',st:'all'},''],
  [{d:'2026-12-02',st:'ate',a:9000},''],[{d:'2026-12-02',st:'gone'},''],[{d:'2026-12-02',st:'used',a:33000},'2026-12-05'],[{d:'2026-12-02',st:'all',b:5399},''],[{d:'2026-12-02',st:'all',b:5400},''],
  [{d:'2026-12-02',st:'all',a:3300,b:2160},''],[{d:'2027-04-01',st:'all',b:10800},''],[{d:'2026-12-10',st:'all'},'2026-12-05'],[{d:'2026-12-02'},''],[{},'']]
  .map(([r, dep]) => { const j = JPR.judge(r, dep); return [j.s, j.by || '', j.tax || 0].join(' ').trim(); }))()"""
JP_WANT = ["ok 2027-01-30 1000", "ok 2027-01-30 0", "no 2027-01-30 0", "wn  0", "no 2027-03-02 0", "no 2027-03-02 0", "ok 2027-03-02 3000", "wn 2027-03-02 0", "ok 2027-03-02 400",
           "ok 2027-03-02 460", "ok 2027-06-30 0", "wn  0", "2027-03-02 0", "0"]
JP_STEPS = """(() => { const $ = i => document.getElementById(i), set = (e, v) => { e.value = v; e.dispatchEvent(new Event('input', {bubbles: true})); e.dispatchEvent(new Event('change', {bubbles: true})); };
  set($('port'), 'NRT1'); set($('dep'), '2026-12-05');
  const one = (d, st, a, b2) => { const c = [...document.querySelectorAll('.rc')].pop(); set(c.querySelector('[data-k=d]'), d); const r = c.querySelector('input[value=' + st + ']'); r.checked = true; r.dispatchEvent(new Event('input', {bubbles: true})); set(c.querySelector('[data-k=a]'), a); set(c.querySelector('[data-k=b]'), b2); };
  one('2026-12-02', 'used', '33,000', ''); $('add').click(); one('2026-12-03', 'ate', '', '6480'); $('add').click(); one('2026-12-04', 'all', '11000', '5400');
  const li = [...document.querySelectorAll('#st li')].map(x => x.innerText), at = w => li.findIndex(x => x.includes(w)), out = {};
  out.order = at('세관 직원에게') > 0 && at('세관 직원에게') < at('여권 스캔') && at('여권 스캔') < at('짐 부치고'); out.floor = at('나리타 1터미널 4층') > 0; out.wifi = at('Customs_WiFi_For_TaxRefund') > 0;
  out.ics = JPR.ics().includes('DTSTART;VALUE=DATE:20261205') && JPR.ics().includes('DTEND;VALUE=DATE:20261206'); out.sum = $('sum-b').innerText;
  set($('port'), 'HIJ'); out.wifi2 = $('st').innerText.includes('Customs_WiFi_For_TaxRefund') || $('st').innerText.includes('Visit Japan Web'); set($('port'), 'NRT1'); return out; })()"""
JP_TAPS = """[...document.querySelectorAll('button, select, input:not([type=radio]):not([type=checkbox]), .ch label, .tg, .jump a, .btn, summary')].filter(e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && r.height < 43.5; }).map(e => (e.innerText || e.id || e.className).slice(0, 20) + ' ' + Math.round(e.getBoundingClientRect().height))"""


def main():
    pre = json.loads(re.search(r"const PRE=(\[[^\]]*\]);", open(os.path.join(ROOT, "sw.js"), encoding="utf-8").read()).group(1))
    pages = [p for p in pre if p.endswith("/") or p.endswith(".html")]
    srv = cdp.Server(ROOT); b = cdp.Browser(375, 812, 1, "light")
    try:
        check(b.go(srv.url), "home page loads")
        man = b.cmd("Page.getAppManifest")
        check(not man.get("errors"), "web manifest has no errors", json.dumps(man.get("errors")))
        errs = b.cmd("Page.getInstallabilityErrors").get("installabilityErrors", [])
        check(not errs, "browser reports the site as installable", json.dumps(errs))

        b.js("navigator.serviceWorker.ready.then(() => true)")
        n = 0
        for _ in range(60):
            n = b.js("caches.keys().then(ks => Promise.all(ks.map(k => caches.open(k).then(c => c.keys())))).then(a => a.flat().length)")
            if n >= 30: break
            time.sleep(0.5)
        check(n >= 30, "offline copy saved on first visit", f"{n} files")
        told = False
        for _ in range(20):
            told = b.js("localStorage.getItem('emk-ready') === '1'")
            if told: break
            time.sleep(0.3)
        check(bool(told), "first visit: the reader is told the guides are now on the phone")
        # Saved data asks the browser once to keep the site's storage, whatever it answers. The stub stands in for the browser's answer (here no) and stays harmless for later pages.
        b.cmd("Page.addScriptToEvaluateOnNewDocument", source="if (navigator.storage) navigator.storage.persist = () => { window.__persist = (window.__persist || 0) + 1; return Promise.resolve(false); }")
        b.js("['emk-persist', 'emk-food', 'emk-addr', 'emk-places', 'emk-saved', 'emk-trip'].forEach(k => localStorage.removeItem(k))")
        b.go(srv.url + "taxi.html", wait=0.6)
        none = b.js("!window.__persist && !localStorage.getItem('emk-persist')")
        b.js("localStorage.setItem('emk-food', JSON.stringify({a: ['peanut'], n: []}))")
        b.go(srv.url + "taxi.html", wait=0.6)
        kept = b.js("window.__persist === 1 && localStorage.getItem('emk-persist') === '1'")
        b.go(srv.url + "taxi.html", wait=0.6)
        check(bool(none) and bool(kept) and b.js("!window.__persist"), "saved trip data: the browser is asked once to keep the site's storage, even when it says no (not before anything is saved)")
        b.js("localStorage.removeItem('emk-food')")
        b.js("localStorage.setItem('emk-install-no', String(Date.now()))")

        small = []
        for page in ("", "taxi.html", "phrases.html", "saved.html", "help.html", "foreign-card-declined-korea.html", "ja/", "vi/phrases.html",
                     "sos.html", "refused.html", "refused.html#taxi", "refused.html#eat/card", "my-card.html", "vi/my-card.html", "vi/sos.html",
                     "nut-allergy-card-korean.html", "ja/korea-without-korean-phone-number.html"):
            b.go(srv.url + page, wait=0.5)
            small += [f"/{page} {x['t']} {x['h']}px" for x in b.js(TAPS)]
        check(not small, "buttons and links are at least 44px tall on the main screens", "; ".join(small[:5]))
        check(b.js("document.querySelectorAll('#jump a').length") == 8 if b.go(srv.url, wait=0.5) else False, "home shows all eight situations as a jump grid")
        # Search matches each word on its own and skips filler words, so the words people type find the trouble screens.
        sr = b.js("""(async () => { loadIdx(); for (let i = 0; i < 30 && !IDX; i++) await new Promise(r => setTimeout(r, 100)); const q = document.getElementById('q'), out = [];
          for (const s of ['lost passport', 'police', 'declined', 'hospital near me', 'money exchange', 'toilet']) { q.value = s; q.dispatchEvent(new Event('input', { bubbles: true }));
            out.push([...document.querySelectorAll('#found a, .gcat li[data-t]:not([hidden]) a')].filter(a => !a.closest('[hidden]')).map(a => a.getAttribute('href').split('#')[0]).join(',')); }
          q.value = ''; q.dispatchEvent(new Event('input', { bubbles: true })); return out; })()""")
        want = ["lost-phone-wallet-passport.html", "sos.html", "foreign-card-declined-korea.html", "pharmacy-hospital.html", "atm-foreign-card-cash.html", "help.html"]
        check(all(w in h for w, h in zip(want, sr or [])), "search finds the right screen for 'lost passport', 'police', 'declined', 'hospital near me', 'money exchange' and 'toilet'", str(sr)[:300])

        # 28차: home is one screen (your trip, tiles, All guides); a tile opens that situation's list; Back returns home.
        home0 = b.js("[document.getElementById('tool').hidden, !document.getElementById('jump').hidden, !document.getElementById('all-row').hidden].join()")
        b.js("document.querySelector('#jump [data-go=move]').click()"); time.sleep(0.3)
        lst = b.js("""(() => { const rows = [...document.querySelectorAll('#main li[data-t]')].filter(li => !li.hidden && li.closest('.gcat:not([hidden])'));
          return [location.hash, document.getElementById('jump').hidden, rows.length, rows.every(li => li.closest('.gcat').dataset.cat === 'move'), document.getElementById('tool-h').textContent].join('|'); })()""")
        b.js("history.back()"); time.sleep(0.4)
        back = b.js("[location.hash, document.getElementById('tool').hidden, !document.getElementById('jump').hidden].join()")
        check(home0 == "true,true,true" and lst.startswith("#c=move|true|") and "|true|" in lst and back == ",true,true", "home shows one screen; a tile opens only that situation's guides, and Back returns home", f"{home0} / {lst} / {back}")
        b.js("document.getElementById('all-row').click()"); time.sleep(0.3)
        n_all = b.js("[...document.querySelectorAll('#main li[data-t]')].filter(li => !li.hidden).length")
        check(n_all == 21, "All guides lists every guide once", str(n_all))

        # Ask cards: staff tap a Korean answer on the full-screen card and the reader sees it in their language.
        b.go(srv.url + "phrases.html", wait=0.5)
        ask = b.js("""(() => { document.querySelector('.sayrow.askrow .sayrow-main').click(); const a = [...document.querySelectorAll('#ans-btns .ans')];
          a[1].click(); const o = document.getElementById('ans-out'); return [a.length, !o.hidden, o.textContent, a[1].getAttribute('aria-pressed')].join('|'); })()""")
        b.js("history.back()"); time.sleep(0.3)
        plain = b.js("(() => { document.querySelector('.sayrow:not(.askrow) .sayrow-main').click(); return document.getElementById('show-ans').hidden; })()")
        b.js("history.back()"); time.sleep(0.3)
        check(ask.startswith("3|true|") and "No, it doesn't" in ask and ask.endswith("|true") and plain, "an ask card shows three Korean answers; a tap shows that answer in English; plain cards show none", ask)

        # A first visit: nothing shown yet, so the seven groups fit one screen.
        b.js("localStorage.removeItem('emk-shown')"); b.go(srv.url + "phrases.html", wait=0.5)
        # Korean cards fold to one row per group with a count; one opens at a time; search opens only groups with a match (29차).
        cf = b.js("""(() => { const f = [...document.querySelectorAll('#cards > details.fold')].filter(x => !x.hidden), vh = innerHeight;
          f[0].open = true; f[1].open = true; const one = f.filter(x => x.open).length; f.forEach(x => x.open = false);
          const fit = f[f.length - 1].getBoundingClientRect().bottom <= vh;
          const ph = document.getElementById('f-pharm'), pa = ph.querySelectorAll('.askrow').length, pn = ph.querySelectorAll('.sayrow').length;
          const q = document.getElementById('cq'); q.value = 'pork'; q.dispatchEvent(new Event('input'));
          const shown = [...document.querySelectorAll('#cards > details.fold')].filter(x => !x.hidden && x.open).map(x => x.id).join(',');
          q.value = ''; q.dispatchEvent(new Event('input'));
          const back = [...document.querySelectorAll('#cards > details.fold')].filter(x => !x.hidden && !x.open).length;
          return [f.length, one, fit, document.querySelector('#fs-pharm .sr').textContent, pa, pn, shown, back === f.length].join('|'); })()""")
        check(cf.startswith("7|1|true|18 cards|4|18|") and "f-ask" in cf and "f-food" in cf and "f-pharm" not in cf.split("|")[6] and cf.endswith("|true"),
              "Korean cards show seven group rows on one screen with counts, one open at a time; search opens only groups with a match", cf)
        # Shown recently: cards shown on this tab come back at the top, newest first, once each; one tap shows the card again with its answers.
        sr = b.js("""(async () => { localStorage.removeItem('emk-shown'); const w = t => new Promise(r => setTimeout(r, t)), h0 = document.getElementById('shown').hidden;
          const ask = document.querySelector('#cards [data-ans]'), say = document.querySelector('#f-basics .sayrow-main');
          for (const b of [ask, say, ask]) { b.click(); await w(150); hideShow(); await w(150); }
          const l = [...document.querySelectorAll('#shown-list .sayrow-main')]; l[0].click(); await w(150);
          const r = [h0, document.getElementById('shown').hidden, l.length, l[0].querySelector('b').textContent === ask.dataset.show, document.querySelectorAll('#ans-btns .ans').length > 0].join('|');
          hideShow(); localStorage.removeItem('emk-shown'); return r; })()""")
        check(sr == "true|false|2|true|true", "Shown recently brings back the last cards on the Korean cards tab, newest first, with their answers", sr)
        b.go(srv.url + "phrases.html#f-pharm", wait=0.5)
        ph = b.js("[document.getElementById('f-pharm').open, document.querySelectorAll('#cards > details.fold[open]').length].join()")
        b.go(srv.url + "help.html", wait=0.5)
        hl = b.js("!!document.querySelector('.near a[href=\"phrases.html#f-pharm\"]')")
        check(ph == "true,1" and hl, "Help links to the pharmacist cards, and the link opens that group", f"{ph} / {hl}")

        # 30차. SOS: the location is read only on a tap, turned into the rescue grid code on the phone, and put into the Korean text.
        org = srv.url.rstrip("/")
        b.cmd("Browser.grantPermissions", origin=org, permissions=["geolocation"])
        b.cmd("Emulation.setGeolocationOverride", latitude=35.33697, longitude=127.73053, accuracy=8)
        b.go(srv.url + "sos.html", wait=0.6)
        b.js("window.__geo = 0; const w0 = navigator.geolocation.watchPosition.bind(navigator.geolocation); navigator.geolocation.watchPosition = (...a) => { window.__geo++; return w0(...a); }")
        grid = b.js("[[37.57097, 126.97694], [35.33697, 127.73053], [35.1152, 129.0414], [37.23917, 131.86972], [33.59, 130.4], [34.2, 129.3], [40, 127], [35.68, 139.76]].map(p => emkGrid(...p) || '-').join('|')")
        idle = b.js("window.__geo + '|' + document.getElementById('sos-out').hidden")
        b.js("document.querySelector('#sos-what .tg[data-id=lost]').click(); document.getElementById('sos-find').click()"); time.sleep(1.2)
        sos = b.js("""(() => { const t = decodeURIComponent(document.getElementById('sos-text').href); document.getElementById('sos-show').click();
          const k = document.getElementById('show-ko').innerText.replace(/\u00a0/g, ' '); return [window.__geo, document.getElementById('sos-code').textContent.replace(/\u00a0/g, ' '), t.startsWith('sms:119'), t.includes('국가지점번호 라마 2094 0462 (35.33697, 127.73053, 오차 약 8m)') && t.includes('길을 잃었어요') && t.includes('영어로 답해'),
          k.includes('라마 2094 0462입니다') && k.includes('영어 통역'), SAY.includes('라마, 이공구사, 공사육이'), document.getElementById('sos-rom').textContent.includes('ra-ma, i-gong-gu-sa, gong-sa-yuk-i')].join('|'); })()""")
        b.js("history.back()"); time.sleep(0.3)
        police = b.js("(() => { document.querySelector('#sos-what .tg[data-id=theft]').click(); return document.getElementById('sos-text').href.startsWith('sms:112') && document.querySelector('.sos-call.pol').classList.contains('on'); })()")
        b.cmd("Emulation.setGeolocationOverride", latitude=37.57097, longitude=126.97694, accuracy=900)
        b.js("document.getElementById('sos-again').click()"); time.sleep(1.0)
        rough = b.js("!document.getElementById('sos-rough').hidden && document.getElementById('sos-rom').textContent.includes('900미터')")
        b.cmd("Emulation.setGeolocationOverride", latitude=35.68, longitude=139.76, accuracy=10)
        b.go(srv.url + "ja/sos.html", wait=0.6); b.js("document.getElementById('sos-find').click()"); time.sleep(1.0)
        out = b.js("document.getElementById('sos-out').hidden && !document.getElementById('sos-msg').hidden && document.getElementById('sos-msg').textContent.includes('韓国の外')")
        check(grid == "다사 5381 5252|라마 2094 0462|마라 4046 8109|사사 8768 2454|-|-|-|-" and idle == "0|true", "SOS works out the rescue grid code for known points, none outside Korea, and reads no location before a tap", grid + " " + idle)
        check(sos == "1|라마 2094 0462|true|true|true|true|true" and police and rough and out, "SOS puts the code, the situation and the language into the Korean text, the full-screen card and the reading; a wide fix says so; outside Korea it says so", f"{sos} {police} {rough} {out}")
        b.cmd("Browser.resetPermissions")
        # Call buttons outside SOS (trouble steps, help) count as help done; SOS call buttons count once, under their own name.
        tap = "window.goatcounter = {count: o => (window.__ev = window.__ev || []).push(o.path)}; document.querySelectorAll('a[href^=\"tel:\"]').forEach(a => a.addEventListener('click', e => e.preventDefault()));"
        b.go(srv.url + "lost-phone-wallet-passport.html", wait=0.5)
        lost = b.js(tap + "const a = document.querySelector('.call-btn'); a.click(); const o = document.createElement('a'); o.href = 'tel:010-1234-5678'; o.addEventListener('click', e => e.preventDefault()); document.body.append(o); o.click(); a.getAttribute('href') + '|' + window.__ev.join(',')")
        b.go(srv.url + "sos.html", wait=0.5)
        sosc = b.js(tap + "document.querySelector('.sos-call[data-n=\"112\"]').click(); document.querySelector('.sos-1330').click(); window.__ev.join(',')")
        n = lost.split("|")[0][4:].replace("+82-2-", "")
        check(lost.endswith("|call/" + n) and sosc == "sos/call-112,call/1330", "a tap on a call button the site built counts once as help done (SOS under its own name; any other number is not counted)", f"{lost} / {sosc}")

        # Food card: taps make one Korean card; staff answers come back in the reader's language; nothing leaves the phone.
        b.js("localStorage.removeItem('emk-food')")
        b.go(srv.url + "my-card.html", wait=0.5)
        empty = b.js("document.getElementById('mc-food').disabled")
        fc = b.js("""(() => { ['peanut', 'fish', 'vegan', 'a_alc'].forEach(i => document.querySelector('[data-id=' + i + ']').click()); document.getElementById('mc-sev').click(); document.getElementById('mc-food').click();
          const k = document.getElementById('show-ko').innerText; const a = [...document.querySelectorAll('#ans-btns .ans')]; a[1].click();
          return [k.includes('땅콩, 생선') && k.includes('조금만 들어가도 위험해요') && k.includes('비건') && k.includes('술') && k.includes('육수'), a.length, document.getElementById('ans-out').textContent.includes("It's in it"),
            document.getElementById('mc-words').textContent.includes('땅콩'), document.getElementById('mc-off').textContent.includes('Fish') && document.getElementById('mc-off').textContent.includes('mackerel'), localStorage.getItem('emk-food')].join('|'); })()""")
        b.js("history.back()"); time.sleep(0.3)
        b.go(srv.url + "ja/my-card.html", wait=0.5)
        mc = b.js("""(() => { document.getElementById('mc-food').click(); const k = document.getElementById('show-ko').innerText;
          return [k.includes('땅콩, 생선'), document.getElementById('show-mean').textContent.includes('ピーナッツ'), document.querySelectorAll('#ans-btns .ans').length].join('|'); })()""")
        b.js("history.back()"); time.sleep(0.3)
        b.go(srv.url + "phrases.html", wait=0.5)
        st = b.js("[...document.querySelectorAll('.mc-st')].map(s => s.textContent).join() + '|' + document.querySelector('#fs-own [aria-hidden]').textContent")
        b.js("localStorage.removeItem('emk-food')")
        check(empty and fc == 'true|5|true|true|true|{"a":["peanut","fish"],"n":["vegan","a_alc"],"s":1}' and mc == "true|true|5" and st == "✓ Saved|1",
              "taps make a Korean food card with staff answers and label words; it opens ready in another language and the cards tab shows it as saved", f"{empty} {fc} / {mc} / {st}")

        # Search pages: the ready-made card opens full screen with the staff answers, adds its foods to the food card, and prints as the card alone.
        b.go(srv.url + "nut-allergy-card-korean.html", wait=0.5)
        lp = b.js("""(() => { document.querySelector('.lp-card [data-fc]').click(); const k = document.getElementById('show-ko').innerText; const a = [...document.querySelectorAll('#ans-btns .ans')]; a[1].click();
          return [k.includes('땅콩') && k.includes('견과류') && k.includes('육수'), a.length, document.getElementById('ans-out').textContent.includes("It's in it")].join('|'); })()""")
        b.js("history.back()"); time.sleep(0.3)
        b.cmd("Emulation.setEmulatedMedia", media="print")
        pr = b.js("[...document.querySelectorAll('.lp > *, .tabbar, footer')].filter(x => x.getBoundingClientRect().height > 0).map(x => x.className.split(' ')[0]).join()")
        b.cmd("Emulation.setEmulatedMedia", media="")
        b.js("localStorage.setItem('emk-food', '{\"a\":[\"egg\"],\"n\":[],\"s\":0}')")
        b.go(srv.url + "my-card.html#pick=peanut,nuts,glu,zzz", wait=0.6)
        pk = b.js("localStorage.getItem('emk-food') + '|' + location.hash + '|' + document.querySelectorAll('.lp-nav a').length")
        b.js("localStorage.removeItem('emk-food')")
        check(lp == "true|5|true" and pr == "mc-top" and pk == '{"a":["egg","peanut","nuts"],"n":["glu"],"s":0}||7',
              "a search page shows its Korean card with staff answers, prints the card alone, and adds its foods to the food card", f"{lp} / {pr} / {pk}")

        # Send the card: the link carries the choice (nothing uploaded) and an empty phone opens the same card, warning included.
        b.go(srv.url + "my-card.html", wait=0.5)
        sd = b.js("""(() => { const s = document.getElementById('mc-send'), h = s.hidden; ['shrimp', 'halal'].forEach(i => document.querySelector('[data-id=' + i + ']').click()); document.getElementById('mc-sev').click();
          let u = ''; navigator.share = o => { u = o.url; return Promise.resolve(); }; s.click(); return h + '|' + u.split('#')[1]; })()""")
        b.js("localStorage.removeItem('emk-food')")
        b.go(srv.url + "my-card.html#pick=shrimp,halal,sev", wait=0.6)
        rc = b.js("localStorage.getItem('emk-food') + '|' + !document.getElementById('mc-send').hidden")
        b.js("localStorage.removeItem('emk-food')")
        check(sd == "true|pick=shrimp,halal,sev" and rc == '{"a":["shrimp"],"n":["halal"],"s":1}|true',
              "the food card is sent as a link and opens the same card on an empty phone", f"{sd} / {rc}")

        # Refused? place, problem, one answer with Korean cards, the reader's own status and a date; Back walks the steps.
        b.js("localStorage.setItem('wik-setup', 'arc|android')")
        b.go(srv.url + "refused.html", wait=0.5)
        rf0 = b.js("document.querySelectorAll('.rf-g a').length + '|' + [...document.querySelectorAll('.rf-g a')].every(a => a.getBoundingClientRect().bottom < innerHeight - 60)")
        b.js("document.querySelector('.rf-g a[href=\"#app\"]').click()"); time.sleep(0.3)
        rf1 = b.js("[...document.querySelectorAll('.rf-step')].filter(s => !s.hidden).map(s => s.querySelectorAll('.rf-list a').length).join()")
        b.js("document.querySelector('.rf-step:not([hidden]) .rf-list a[href=\"#app/id\"]').click()"); time.sleep(0.3)
        rf2 = b.js("""(() => { const a = [...document.querySelectorAll('.rf-ans')].filter(s => !s.hidden); return [a.length, a[0].dataset.a, a[0].querySelectorAll('.sayrow').length, a[0].querySelector('.pill').className, a[0].querySelector('.rf-who').textContent, !!a[0].querySelector('time.ck[datetime]')].join('|'); })()""")
        b.js("history.back()"); time.sleep(0.3); b.js("history.back()"); time.sleep(0.3)
        rf3 = b.js("!document.getElementById('rf-1').hidden")
        bad = b.js("""(() => { const D = JSON.parse(document.getElementById('rf-data').textContent), out = []; for (const p in D.q) for (const a of D.q[p]) { const s = document.querySelector('.rf-ans[data-a="' + p + '/' + a + '"]');
          if (!s || !s.querySelector('.rf-now p:last-child').textContent || !s.querySelector('.rf-fail p:last-child').textContent || !(s.querySelector('.sayrow') || s.querySelector('#myaddr')) || !(s.querySelector('time.ck') || s.querySelector('.hint'))) out.push(p + '/' + a); } return out.join(); })()""")
        b.js("localStorage.removeItem('wik-setup')")
        check(rf0 == "8|true" and rf1 == "4" and rf2 == "1|app/id|1|pill ok|Resident (ARC) · Android|true" and rf3 and not bad, "Refused? gives one dated answer with Korean to show in two taps, for the reader's setup, and Back walks the steps", f"{rf0} {rf1} {rf2} {rf3} {bad}")

        # Trip mode: home shows only what is due; My trip opens the current stage; a reminder is a valid calendar file made on the phone.
        trip = lambda a, z: f"(() => {{ const p = n => {{ const t = new Date(Date.now() + n * 864e5); return t.getFullYear() + '-' + String(t.getMonth() + 1).padStart(2, '0') + '-' + String(t.getDate()).padStart(2, '0'); }}; localStorage.setItem('emk-trip', JSON.stringify({{from: p({a}), to: p({z})}})); }})()"
        see = "[(document.querySelector('#trip-now .tn-h b') || {}).textContent, document.querySelectorAll('#trip-now .tn li').length, document.querySelector('#today .ready-cta').hidden, document.getElementById('trip-now').hidden].join('|')"
        got = []
        for a, z in ((3, 10), (0, 7), (-3, 4), (-6, 1), (-7, 0), (-12, -5)):
            b.js(trip(a, z)); b.go(srv.url, wait=0.4); got.append(b.js(see))
        check(got[0] == "3 days to go|2|false|false" and got[1] == "Day 1 of 8|2|true|false" and got[2] == "Day 4 of 8|1|true|false" and got[3] == "Day 7 of 8|2|true|false" and got[4] == "You leave today|2|true|false" and got[5].endswith("|false|true"),
              "trip mode: home shows the countdown, the day, and only what is due; after the trip it steps aside", " / ".join(map(str, got)))
        b.js(trip(-6, 1)); b.go(srv.url + "saved.html", wait=0.5)
        dg = b.js("""(() => { const o = [...document.querySelectorAll('.dg[open]')], li = o[0].querySelector('li'); li.querySelector('.dy-t').click();
          const f = emkIcs('x', 'a, b; c', Date.UTC(2027, 0, 5), '19'), BS = String.fromCharCode(92), NL = String.fromCharCode(13, 10); return [o.length, document.querySelector('.dg') === o[0], li.className, localStorage.getItem('emk-days'),
            f.startsWith('BEGIN:VCALENDAR' + NL + 'VERSION:2.0') && f.includes('DTSTART:20270105T190000') && f.includes('SUMMARY:a' + BS + ', b' + BS + '; c') && f.includes('BEGIN:VALARM') && f.endsWith('END:VCALENDAR' + NL) && f.split(NL).every(l => new TextEncoder().encode(l).length <= 75)].join('|'); })()""")
        b.js("['emk-trip', 'emk-days'].forEach(k => localStorage.removeItem(k)); localStorage.setItem('wik-setup', 'arc|android'); localStorage.setItem('emk-moved', '2030-03-01')")
        b.go(srv.url + "saved.html", wait=0.5)
        arc = b.js("[document.querySelectorAll('.dg').length, (document.querySelector('.dy-by') || {}).textContent].join('|')")
        b.js("['wik-setup', 'emk-moved'].forEach(k => localStorage.removeItem(k))")
        check(dg == '1|true|off|["eve_bag"]|true' and arc == "1|Report by Mar 15 · F-4: Mar 14", "My trip opens the current stage, remembers ticks, and makes a valid calendar reminder; residents get the address-report date", f"{dg} / {arc}")

        # Find nearby: six Korean search words that open Naver Map.
        b.go(srv.url + "help.html", wait=0.5)
        near = b.js("[...document.querySelectorAll('.near-a')].map(a => decodeURIComponent(a.href)).join(' ')")
        check(near.count("map.naver.com/p/search/") == 6 and "약국" in near and "응급실" in near, "Help finds a pharmacy, ER and four more nearby in Naver Map with the Korean word", near[:120])
        # A tap through to an official Korean site counts once as go/<site>; other outside links do not.
        b.go(srv.url + "k-eta-entry-requirements.html", wait=0.5)
        go = b.js("window.goatcounter = {count: o => (window.__ev = window.__ev || []).push(o.path)}; document.querySelectorAll('a[href^=\"http\"]').forEach(a => a.addEventListener('click', e => e.preventDefault())); [...document.querySelectorAll('a[href*=\"k-eta.go.kr\"]')][0].click(); [...document.querySelectorAll('a[href*=\"e-arrivalcard.go.kr\"]')][0].click(); ([...document.querySelectorAll('a[href^=\"http\"]')].find(a => !a.href.includes('.go.kr') && !a.href.startsWith(location.origin)) || {click() {}}).click(); window.__ev.join(',')")
        check(go == "go/k-eta.go.kr,go/e-arrivalcard.go.kr", "a tap through to an official Korean site counts as help done; other outside links do not", go)

        # My trip: tools fold to rows that show their state; one opens at a time.
        b.js("localStorage.setItem('emk-addr', 'FOLD TEST 1'); localStorage.setItem('emk-places', JSON.stringify(['A', 'B']))")
        b.go(srv.url + "saved.html", wait=0.5)
        fl = b.js("""(() => { const f = [...document.querySelectorAll('#folds > details.fold')], st = id => document.getElementById('fs-' + id).textContent;
          f[0].open = true; f[1].open = true; return [f.length, f.filter(x => x.open).length, st('addr'), st('places')].join('|'); })()""")
        b.js("localStorage.removeItem('emk-addr'); localStorage.removeItem('emk-places')")
        check(fl == "7|1|FOLD TEST 1|2 saved", "My trip folds its tools to seven rows with their state, one open at a time", fl)
        b.go(srv.url + "taxi.html", wait=0.5)
        check(b.js("[...document.querySelectorAll('.guide-acts .act')].every(x => { const c = getComputedStyle(x); return c.backgroundColor !== c.color; })"), "save and share buttons on a guide are visible (icon colour differs from the button)")

        # Standing rule (docs/critique.md 26차): short lines, details behind a tap. Words a reader sees on a 375px phone.
        b.js(TD.READY); over = []
        for page, name, kind in TD.PAGES:
            b.go(srv.url + page, wait=0.5); r = b.js(TD.JS); lim = TD.LIMITS[kind]
            if r["first"] > lim["first"] or r["sentences"] > lim["sentences"] or r["all"] > lim["all"]: over.append(f"{name} {r['first']}/{r['sentences']}/{r['all']}")
        b.js("localStorage.removeItem('emk-rc'); localStorage.removeItem('emk-rc-score')")
        check(not over, "main screens stay short: words on the first screen, long lines and whole page within the limits", "; ".join(over))

        b.go(srv.url + "taxi.html", wait=0.5)
        b.js("document.querySelector('[data-show]').click()")
        opened = b.js("!document.getElementById('show').hidden")
        b.js("history.back()"); time.sleep(0.5)
        check(opened and b.js("document.getElementById('show').hidden && location.pathname === '/taxi.html'"), "the Back button closes a full-screen card and stays on the guide")
        # Make your own card: a tap in the box is for typing. No wrapper may carry data-show or data-copy, or the site-wide handlers treat it as one big button.
        b.go(srv.url + "phrases.html", wait=0.5)
        own = b.js("(() => { document.getElementById('own-in').click(); const s = document.getElementById('show').hidden; document.getElementById('own-in').value = '테스트'; document.getElementById('own-show').click(); return [s, document.getElementById('show-ko').textContent, document.querySelectorAll(':not(button)[data-show], :not(button)[data-copy]').length].join('|'); })()")
        b.js("history.back()"); time.sleep(0.3)
        check(own == "true|테스트|0", "a tap in the own-card box lets the reader type (no full-screen card), and Show opens their own Korean", own)

        # Setup choice on a guide: one tap switches the answer and is remembered.
        b.js("localStorage.removeItem('wik-setup')"); b.go(srv.url + "taxi.html", wait=0.5)
        before = b.js("[...document.querySelectorAll('.answer .pv')].filter(x => !x.hidden).length")
        b.js("document.getElementById('setup-change').click(); document.querySelector('#setup [data-p=arc]').click()")
        check(before == 1 and b.js("localStorage.getItem('wik-setup') === 'arc|ios' && document.querySelector('.answer .pv:not([hidden])').dataset.p === 'arc'"), "a guide lets the reader pick a setup in one tap and remembers it")
        b.js("localStorage.removeItem('wik-setup')")

        # Places to go: a Google Maps link gives up its place name; each place opens in Naver Map and KakaoMap.
        b.go(srv.url + "saved.html", wait=0.5)
        add = "(v => { document.getElementById('pl-in').value = v; document.getElementById('pl-form').requestSubmit(); return (document.querySelector('#pl-list b') || {}).textContent || ''; })"
        name = b.js(add + "('https://www.google.com/maps/place/Gyeongbokgung+Palace/@37.57,126.97,17z')")
        links = b.js("[...document.querySelectorAll('#pl-list li:first-child a')].map(a => a.href).join(' ')")
        check(name == "Gyeongbokgung Palace" and "map.naver.com/p/search/Gyeongbokgung" in links and "map.kakao.com/link/search/Gyeongbokgung" in links, "places list reads a Google Maps link and opens the place in Naver Map and KakaoMap", name)
        mp = b.js("window.goatcounter = {count: o => (window.__ev = window.__ev || []).push(o.path)}; document.querySelectorAll('a[href^=\"http\"]').forEach(a => a.addEventListener('click', e => e.preventDefault())); document.querySelectorAll('#pl-list li:first-child a').forEach(a => a.click()); window.__ev.join(',')")
        check(mp == "map/naver,map/kakao", "opening a saved place in Naver Map or KakaoMap counts as help done, without the place name", mp)
        b.js("document.querySelector('#pl-list .pl-name').click()")
        check(b.js("!document.getElementById('show').hidden && document.getElementById('show-ko').textContent.includes('Gyeongbokgung')"), "a saved place shows full screen for a driver in one tap")
        b.js("history.back()"); time.sleep(0.3)
        # Share sheet: Naver Map and Google Maps shares add the place by name, and the address bar keeps no trace of it.
        q = urllib.parse.urlencode({"text": "[네이버 지도]\n남산서울타워\n서울 용산구 남산공원길 105\nhttps://naver.me/abc"})
        b.go(srv.url + "saved.html?" + q, wait=0.6)
        sh1 = b.js("JSON.parse(localStorage.getItem('emk-places'))[0] + '|' + location.search")
        b.go(srv.url + "saved.html?" + urllib.parse.urlencode({"title": "", "text": "Lotte World Tower\nhttps://maps.app.goo.gl/xyz"}), wait=0.6)
        sh2 = b.js("JSON.parse(localStorage.getItem('emk-places'))[0] + '|' + location.search")
        mf = json.load(open(os.path.join(ROOT, "manifest.webmanifest"), encoding="utf-8")).get("share_target", {})
        check(sh1 == "남산서울타워|" and sh2 == "Lotte World Tower|" and mf.get("action") == "/saved.html" and mf.get("params", {}).get("text") == "text",
              "a place shared from Naver Map or Google Maps lands in Places to go by name, and the address bar keeps no trace of it", f"{sh1} / {sh2} / {mf}")
        b.js("history.back(); localStorage.removeItem('emk-places'); localStorage.setItem('emk-addr', 'TEST ADDRESS 110')"); time.sleep(0.3)
        b.go(srv.url, wait=0.5)
        check(b.js("!!document.querySelector('.quick-driver') && document.querySelector('.quick-driver b').textContent === 'TEST ADDRESS 110'"), "with a stay address saved, the home screen offers the driver card in one tap")
        b.js("localStorage.removeItem('emk-addr')")
        # With a food card made, home opens the Korean card for staff in one tap.
        b.js("localStorage.setItem('emk-food', '{\"a\":[\"peanut\"],\"n\":[],\"s\":1}')"); b.go(srv.url, wait=0.5)
        b.js("[...document.querySelectorAll('.quick-driver')].find(x => x.textContent.includes('🍽')).click()"); time.sleep(0.8)
        qf = b.js("location.pathname + '|' + !document.getElementById('show').hidden + '|' + document.getElementById('show-ko').innerText.includes('땅콩')")
        b.js("localStorage.removeItem('emk-food')")
        check(qf == "/my-card.html|true|true", "with a food card made, the home screen opens the Korean card for staff in one tap", qf)

        # Holiday alerts follow the trip dates: Seollal 2027 shows for a trip over 6 to 9 Feb, and nothing shows for a June trip.
        b.js("localStorage.setItem('emk-trip', JSON.stringify({from: '2027-02-04', to: '2027-02-10'}))"); b.go(srv.url, wait=0.5)
        inside = b.js("!document.getElementById('alerts-wrap').hidden && document.querySelectorAll('#alerts .alert').length === 1")
        b.js("localStorage.setItem('emk-trip', JSON.stringify({from: '2027-06-01', to: '2027-06-10'}))"); b.go(srv.url, wait=0.5)
        check(inside and b.js("document.getElementById('alerts-wrap').hidden"), "holiday alerts show only for holidays inside the trip dates")
        b.js("localStorage.removeItem('emk-trip')")

        # "Right now" strip follows the Korean clock (UTC+9) and the saved trip: 23:00, after midnight, a public holiday, the leaving day.
        at = "(() => { const R = Date, t = R.UTC(%s); class D extends R { constructor(...a) { a.length ? super(...a) : super(t); } static now() { return t; } } window.Date = D; })()"
        rows = "[document.getElementById('now').hidden, ...[...document.querySelectorAll('#now [data-now]')].filter(li => !li.hidden).map(li => li.dataset.now)].join('|')"
        got = []
        for utc, a, z, done in (("2027, 4, 7, 14, 30", "05-04", "05-10", "[]"), ("2027, 4, 7, 17", "05-04", "05-10", "[]"), ("2027, 4, 5, 1", "05-04", "05-10", "[]"),
                                ("2027, 4, 10, 3", "05-04", "05-10", "[]"), ("2027, 4, 10, 3", "05-04", "05-10", '["eve_tm"]'), ("2027, 4, 7, 14, 30", "06-01", "06-10", "[]")):
            sid = b.cmd("Page.addScriptToEvaluateOnNewDocument", source=at % utc)["identifier"]
            b.js(f"localStorage.setItem('emk-trip', JSON.stringify({{from: '2027-{a}', to: '2027-{z}'}})); localStorage.setItem('emk-days', '{done}')"); b.go(srv.url, wait=0.4)
            got.append(b.js(rows) + ("|" + b.js("document.querySelector('#now [data-hol]').textContent") if len(got) == 2 else ""))
            b.cmd("Page.removeScriptToEvaluateOnNewDocument", identifier=sid)
        b.js("['emk-trip', 'emk-days'].forEach(k => localStorage.removeItem(k))")
        check(got[:2] == ["false|night", "false|late"] and got[2].startswith("false|hol|") and "Children's Day" in got[2] and got[3:] == ["false|tm", "true", "true"],
              "home 'Right now' strip shows last trains at night, a holiday note, the T-money refund on the leaving day, and nothing outside the trip", " / ".join(got))

        # Offline pack: My trip reports every file for this language as saved.
        b.go(srv.url + "saved.html", wait=0.5); state = ""
        for _ in range(30):
            state = b.js("document.getElementById('pk-bar').style.width")
            if state == "100%": break
            time.sleep(0.4)
        check(state == "100%" and b.js("document.getElementById('pk-state').classList.contains('ok')"), "offline pack reports the whole language pack as saved", state)

        # Sharing: the list travels in the link; the other phone asks first and adds it only on a tap.
        b.js("localStorage.setItem('emk-addr', 'STAY 110'); localStorage.setItem('emk-places', JSON.stringify(['PLACE A', 'PLACE B']))")
        b.go(srv.url + "saved.html", wait=0.5); b.js("document.getElementById('share-make').click()")
        link = b.js("document.getElementById('share-out').dataset.link || ''")
        qr = b.js("!!document.querySelector('#share-qr svg')")
        b.js("localStorage.removeItem('emk-addr'); localStorage.removeItem('emk-places')")   # now it is the companion's phone
        b.go(link, wait=0.6)
        asked = b.js("!document.getElementById('import').hidden && !localStorage.getItem('emk-places')")
        b.js("document.getElementById('import-yes').click()"); time.sleep(1.0)
        got = b.js("[localStorage.getItem('emk-addr'), localStorage.getItem('emk-places'), location.hash].join('|')")
        check("#t=" in link and qr and asked and got == 'STAY 110|["PLACE A","PLACE B"]|', "a shared link or QR copies the stay address and places to another phone after asking", got)
        cpl = b.js("Object.defineProperty(navigator, 'clipboard', {value: {writeText: () => Promise.resolve()}, configurable: true}); window.goatcounter = {count: o => (window.__ev = window.__ev || []).push(o.path)}; document.querySelector('#pl-list li:first-child .pl-acts button.btn').click(); new Promise(r => setTimeout(() => r((window.__ev || []).join(',')), 200))")
        check(cpl == "copy-place", "copying a saved place counts once as help done, without the place name; a tap in the places list never copies its 'Copy' label", cpl)
        b.js("localStorage.removeItem('emk-addr'); localStorage.removeItem('emk-places')")

        # e-Arrival Card helper: landing 10 Jan 2030 12:00 Korea time means the window opens 7 Jan 12:00; landing in 30 hours means it is open now.
        b.go(srv.url + "k-eta-entry-requirements.html", wait=0.5)
        setv = "(v => { const i = document.getElementById('ar-in'); i.value = v; i.dispatchEvent(new Event('input')); return document.querySelector('.ar-main').textContent + '|' + document.querySelector('.ar-state').className; })"
        far = b.js(setv + "('2030-01-10T12:00')")
        soon = b.js(setv + "(new Date(Date.now() + 39 * 3600e3).toISOString().slice(0, 16))")
        check("Jan 7" in far and "12:00" in far and far.endswith("wait") and soon.endswith("open"), "arrival helper works out the 72-hour window in Korea time", far)
        # Its reminder: a calendar file that rings when the window opens (7 Jan 2030 12:00 Korea time = 03:00 UTC), shown only while the window is still ahead.
        bell = b.js(setv + "(new Date(Date.now() + 39 * 3600e3).toISOString().slice(0, 16))") and b.js("document.querySelector('.ar-bell').hidden")
        b.js(setv + "('2030-01-10T12:00')")
        ics = b.js("""(() => { let blob; URL.createObjectURL = x => { blob = x; return 'blob:x'; }; window.goatcounter = {count: o => (window.__ev = window.__ev || []).push(o.path)}; window.__ev = [];
          const btn = document.querySelector('.ar-bell'), shown = !btn.hidden; btn.click(); return blob.text().then(t => shown + '|' + /DTSTART:20300107T030000Z/.test(t) + '|' + /TRIGGER:PT0S/.test(t) + '|' + window.__ev.join(',')); })()""")
        check(bell and ics == "true|true|true|arrival-remind", "the arrival helper's reminder rings when the window opens, in UTC, and counts once", f"{bell} / {ics}")

        # Dated facts expire on the phone: a step with a last day is hidden from the next day, and an ended event says so.
        b.go(srv.url + "christmas-in-seoul-2026-markets-lights-by-date.html", wait=0.5)
        dated = b.js("""(() => { const li = [...document.querySelectorAll('.flow-steps > li[data-until]')], end = document.querySelector('[data-after]');
          if (li.length < 2 || !end) return 'missing';
          li[0].dataset.until = '2000-01-01'; li[1].dataset.until = '2999-01-01'; end.dataset.after = '2000-01-01'; window.emkDated();
          const a = [li[0].hidden, li[1].hidden, end.hidden].join(); end.dataset.after = '2999-01-01'; window.emkDated(); return a + '|' + end.hidden; })()""")
        check(dated == "true,false,false|true", "a dated step is hidden after its last day and an ended event says so", dated)
        b.js("localStorage.removeItem('emk-landing')")
        # Passport picker and 2027 holidays: the reader's own pick, trip dates and calendar file count once each as help done; the stored pick shown on load does not.
        spy = "window.goatcounter = {count: o => (window.__ev = window.__ev || []).push(o.path)}; true"
        b.go(srv.url + "korea-entry-by-passport.html", wait=0.5); b.js(spy)
        b.js("(s => { s.value = 'US'; s.dispatchEvent(new Event('change')); document.querySelector('.en-tg .tg:not([aria-pressed=\"true\"])').click(); })(document.getElementById('en-pass'))")
        en = b.js("(window.__ev || []).join(',')")
        b.go(srv.url + "korea-entry-by-passport.html", wait=0.5); b.js(spy)
        en2 = b.js("(window.__ev || []).join(',') + '|' + document.getElementById('en-pass').value")
        b.go(srv.url + "korea-public-holidays-2027.html", wait=0.5); b.js(spy)
        hd = b.js("(() => { const f = document.getElementById('hd-from'), t = document.getElementById('hd-to'); f.value = '2027-02-05'; f.dispatchEvent(new Event('change')); t.value = '2027-02-10'; t.dispatchEvent(new Event('change')); f.dispatchEvent(new Event('change')); const a = document.querySelector('.hd-acts a[download]'); a.addEventListener('click', e => e.preventDefault()); a.click(); a.click(); return (window.__ev || []).join(','); })()")
        check(en == "entry/answer" and en2 == "|US" and hd == "holidays/trip,holidays/ics", "passport picker and 2027 holidays: the reader's pick, trip dates and calendar file count once each as help done", f"{en} / {en2} / {hd}")
        b.js("['emk-passport', 'emk-trip'].forEach(k => localStorage.removeItem(k))")

        # Korea Ready check: taps only; the plan, the score, My trip and the home screen follow the answers.
        b.js("['wik-setup', 'emk-rc', 'emk-rc-x', 'emk-rc-score', 'emk-trip', 'emk-saved'].forEach(k => localStorage.removeItem(k))")
        b.go(srv.url + "ready.html", wait=0.5)
        first = b.js("!document.getElementById('rd-q').hidden && document.querySelectorAll('#rd-opts .opt-big').length === 3 && document.getElementById('rd-result').hidden")
        small = [f"{x['t']} {x['h']}px" for x in b.js(TAPS)]
        taps = b.js(READY_RUN)
        res = b.js("""(() => { const D = JSON.parse(document.getElementById('ready-data').textContent), m = /(\\d+)\\/(\\d+)/.exec(document.getElementById('rd-score').textContent) || [0, -1, -1];
          return { shown: !document.getElementById('rd-result').hidden, d: +m[1], n: +m[2], apps: document.querySelectorAll('#rd-apps details').length,
            dated: [...document.querySelectorAll('#rd-apps details')].every(x => x.querySelector('time.ck[datetime]')), nc: document.querySelectorAll('#rd-apps .rd-nc').length,
            wallet: !!document.querySelector('#rd-steps label[for="rd-x-pay-wallet"] a[href*="koreajoongangdaily"]'), entry: !!document.querySelector('#rd-steps a.go[href="korea-entry-by-passport.html"]'), later: document.querySelectorAll('#rd-later input').length,
            setup: localStorage.getItem('wik-setup'), trip: localStorage.getItem('emk-trip'), busan: (localStorage.getItem('emk-saved') || '').includes(D.guides.busan[0]),
            card: document.getElementById('rd-card').toDataURL().length }; })()""")
        small += [f"result {x['t']} {x['h']}px" for x in b.js(TAPS)]
        check(first and taps <= 9 and res["shown"] and res["d"] == 1 and res["n"] >= 9 and res["apps"] >= 5 and res["dated"] and res["nc"] >= 1 and res["wallet"] and res["entry"] and res["later"] >= 3,
              "Korea Ready check: taps only give a dated plan for this phone setup, with the open question marked 'needs check' and the K-ETA step one tap from the passport check", json.dumps(res))
        check(str(res["setup"]).startswith("visitor|") and "2027-02-05" in str(res["trip"]) and res["busan"] and res["card"] > 5000 and not small,
              "Korea Ready check fills My trip (setup, dates, guides), draws the share card, and its buttons are thumb-sized", json.dumps(res) + " " + "; ".join(small[:4]))
        # The typeface's stylesheet can arrive after the card is drawn: a font load must draw the card again (wiped here first).
        redrawn = b.js("(() => { const c = document.getElementById('rd-card'); c.getContext('2d').clearRect(0, 0, c.width, c.height); const blank = c.toDataURL().length;"
                       " document.fonts.dispatchEvent(new Event('loadingdone')); return c.toDataURL().length > blank + 5000; })()")
        check(bool(redrawn), "Korea Ready: the share card is drawn again when a web font arrives late")
        b.js("document.querySelector('#rd-steps input:not(:checked):not(:disabled)').click()")
        b.go(srv.url, wait=0.5)
        home = b.js("(() => { const a = document.querySelector('.ready-cta.done .ready-sub'); return (a ? a.textContent : '') + '|' + !document.getElementById('alerts-wrap').hidden; })()")
        b.go(srv.url + "ja/ready.html", wait=0.5)
        ja = b.js("document.getElementById('rd-score').textContent + '|' + document.querySelectorAll('#rd-apps details').length + '|' + !document.getElementById('rd-result').hidden")
        b.js("document.getElementById('rd-redo').click()")
        again = b.js("!document.getElementById('rd-q').hidden && document.getElementById('rd-result').hidden")
        check(f"2/{res['n']}" in home and home.endswith("|true") and f"/{res['n']}|" in ja and ja.endswith("|true") and again,   # ticks are kept per language, the answers are shared
              "after the check, the home screen shows the plan's progress and the holiday inside the trip; the result reopens in other languages and answers can be changed", home + " " + ja)
        b.js("localStorage.removeItem('emk-trip'); localStorage.removeItem('emk-saved'); localStorage.removeItem('wik-setup')")

        b.cmd("Network.enable"); b.cmd("Network.emulateNetworkConditions", offline=True, latency=0, downloadThroughput=-1, uploadThroughput=-1); time.sleep(0.5)
        strip = b.js("(() => { const s = document.querySelector('.net-strip'); return !!s && !s.hidden && s.textContent.length > 5; })()")
        b.cmd("Network.emulateNetworkConditions", offline=False, latency=0, downloadThroughput=-1, uploadThroughput=-1); time.sleep(0.5)
        check(strip and b.js("document.querySelector('.net-strip').hidden"), "an offline strip shows while there is no connection and goes away after")

        r = b.js(SWEEP % json.dumps(pages))
        check(not r["overflow"], f"{len(pages)} pages fit a 375px screen", ", ".join(r["overflow"][:5]))
        check(not r["noTabs"], "every page has the four bottom tabs", ", ".join(r["noTabs"][:5]))
        check(not r["noApp"], "every page loads the shared app script", ", ".join(r["noApp"][:5]))
        # Passport check: a visa-needing passport sees the Jeju exception (dated by its own notices) unless it is one of the 23 left out, or only changes planes.
        b.go(srv.url + "korea-entry-by-passport.html", wait=0.5)
        pick = "(c => { const s = document.getElementById('en-pass'); s.value = c; s.dispatchEvent(new Event('change')); const r = [...document.querySelectorAll('#en-out .en-row')].find(x => x.textContent.includes('Jeju exception')); return r ? r.querySelector('time').getAttribute('datetime') : '-'; })"
        jj = [b.js(pick + "('VN')"), b.js(pick + "('PK')")]
        b.js("document.querySelector('.en-tg[data-k=trip] .tg[data-v=air]').click()"); jj.append(b.js(pick + "('VN')")); b.js("document.querySelector('.en-tg[data-k=trip] .tg[data-v=visit]').click(); localStorage.removeItem('emk-passport')")
        check(jj == ["2026-12-05", "-", "-"], "passport check: Vietnam sees the dated Jeju exception; Pakistan (one of the 23 left out) and a plane change inside the airport do not", str(jj))
        # Smart Entry gates: Japan and Canada (on the official 42) see the dated row with their own name; the US (not on it) does not.
        ses = "(c => { const s = document.getElementById('en-pass'); s.value = c; s.dispatchEvent(new Event('change')); const r = [...document.querySelectorAll('#en-out .en-row')].find(x => x.textContent.includes('Smart Entry')); return r ? r.querySelector('time').getAttribute('datetime') + (r.textContent.includes('{c}') ? '{c}' : '') : '-'; })"
        sg = [b.js(ses + "('JP')"), b.js(ses + "('CA')"), b.js(ses + "('US')")]; b.js("localStorage.removeItem('emk-passport')")
        check(sg == ["2026-12-08", "2026-12-08", "-"], "passport check: Japan and Canada see the dated Smart Entry gate row, the US does not", str(sg))

        # The sweep opened pages in five languages, so the worker may still be switching language packs: let it finish first.
        # A reader uses one language at a time: open the English home and wait until its worker is the active one and nothing is queued.
        b.go(srv.url, wait=0.5)
        for _ in range(75):
            if b.js("navigator.serviceWorker.getRegistration().then(r => !!r && !!r.active && /l=en$/.test(r.active.scriptURL) && !r.installing && !r.waiting)"): break
            time.sleep(0.2)
        # 32차: the Korean Japan tax refund page (rules, airport steps, calendar, tap sizes, its own offline copy).
        b.go(srv.url + "ko/japan-tax-refund.html", wait=1.0)
        got = b.js(JP_RULES); bad = [f"{w} got {g}" for w, g in zip(JP_WANT, got) if w != g]
        check(len(got) == len(JP_WANT) and not bad, f"Japan tax refund: {len(JP_WANT)} receipt rules give the official answer", "; ".join(bad[:3]))
        r = b.js(JP_STEPS)
        check(r["order"] and r["floor"] and r["wifi"] and not r["wifi2"] and r["ics"] and r["sum"] == "약 4,400엔", "Japan tax refund: steps fit the trip (floor, Wi-Fi only where it exists, customs first when something was eaten), total and calendar file", str(r))
        t = b.js(JP_TAPS); check(not t and b.js("document.documentElement.scrollWidth") <= 375, "Japan tax refund: fits 375px, everything tappable is 44px or more", str(t)[:200])
        k = b.js("navigator.serviceWorker.ready.then(() => new Promise(r => setTimeout(r, 800))).then(() => caches.keys())")
        check(any(x.startswith("jpr-") for x in k) and any(x.startswith("emk-") for x in k), "Japan tax refund: its offline copy sits next to the app's", str(k))
        # 33차: the daily Seoul price game in five languages (its records stay on the phone, so the phone is cleared before each).
        for code in ("", "ja/", "zh-tw/", "zh-cn/", "vi/"):
            b.go(srv.url + "won/" + code, wait=0.8); b.js("localStorage.removeItem('wad1')"); b.go(srv.url + "won/" + code, wait=0.8)
            r = b.js(WON_RUN); name = code.rstrip("/") or "en"
            fine = r["board"] == 5 and r["score"] and r["bill"] and r["kept"] == 5 and r["sum"] == "11500" and all(x is True or (isinstance(x, str) and len(set(x.split("="))) == 1) for x in r["seen"]) and r["pic"] == "1080x1350 true" and r["img"] == 1350
            check(fine, f"Seoul price game ({name}): a full round by taps scores right, shows sources, keeps the result and draws the picture", str(r)[:400])
            check(not r["small"] and not r["wide"], f"Seoul price game ({name}): fits 375px, everything tappable is 44px or more", str(r["small"][:4]) + str(r["wide"]))
        b.go(srv.url + "won/", wait=0.8)
        pts = b.js("%s.map(x => WAD.pts(x[0], x[1]))" % json.dumps(WON_PTS)); check(pts == [x[2] for x in WON_PTS], "Seoul price game: seven scoring rules", str(pts))
        same = b.js("JSON.stringify([1, 5, 40].map(WAD.setOf))"); b.go(srv.url + "won/vi/", wait=0.8)
        check(b.js("JSON.stringify([1, 5, 40].map(WAD.setOf).map(d => d.map(q => [q.c, q.p, q.l])))") == json.dumps([[[q["c"], q["p"], q["l"]] for q in d] for d in json.loads(same)], separators=(",", ":")), "Seoul price game: everyone gets the same five on the same date, in any language")
        b.js("localStorage.removeItem('wad1')"); b.go(srv.url + "won/ja/#1-62", wait=0.8)
        check(b.js("!!document.querySelector('.fr') && document.querySelector('.fr').textContent.includes('62') && [...document.querySelectorAll('.lg a')].every(a => a.hash === '#1-62')"), "Seoul price game: a friend's link shows the score to beat, also after a language change")
        late = []; raw = "(() => { const n = new Date(), d = JSON.parse(document.getElementById('won-data').textContent); return Math.floor((Date.UTC(n.getFullYear(), n.getMonth(), n.getDate()) - d.start) / 864e5) + 1; })()"
        now = b.js(raw)  # the day number today; 0 or less before day 1
        for code, day in (("", 0), ("", 1), ("ja/", 2), ("zh-tw/", 6), ("zh-cn/", 29), ("vi/", 41), ("", 201)):
            b.js("localStorage.removeItem('wad1')"); sid = b.cmd("Page.addScriptToEvaluateOnNewDocument", source=WON_SHIFT % (day - now))["identifier"]
            b.go(srv.url + "manifest.webmanifest", wait=0.1); b.go(srv.url + "won/" + code, wait=0.8); r = b.js(WON_LATE); t = max(1, day)
            b.cmd("Page.removeScriptToEvaluateOnNewDocument", identifier=sid)
            if r["t"] != t or r["n"] != (0 if t == 1 else min(t, 30)) or r["y"] != (5 if t > 1 else 0) or r["tm"] != (1 if day > 0 else 0) or r["row"] != "1,1" or r["streak"] != "1" or r["bad"]: late.append(f"day {day}: {r}")
            b.go(srv.url + "won/", wait=0.8)
        check(not late, "Seoul price game: the evening before day 1, on days 1, 2, 6, 29, 41 and 201, earlier days, yesterday's answers and the days in a row stay right", str(late)[:500])
        k = b.js("navigator.serviceWorker.ready.then(() => new Promise(r => setTimeout(r, 800))).then(() => caches.keys())")
        check(all(any(x.startswith(p) for x in k) for p in ("won-", "jpr-", "emk-")), "Seoul price game: its offline copy sits next to the others", str(k))
        time.sleep(1.0)
        srv.stop()  # from here on there is no server: only the copy on the "phone" can answer
        for page in ("", "taxi.html", "phrases.html", "saved.html", "help.html", "privacy.html", "lost-phone-wallet-passport.html", "foreign-card-declined-korea.html", "ready.html", "sos.html", "refused.html", "my-card.html"):
            ok = b.go(srv.url + page, wait=0.6) and b.js("document.querySelectorAll('.tabbar a').length === 4 && document.title.includes('EasyModeKorea')")
            why = b.last_error or (b.js("location.href + ' | ' + document.title + ' | tabs ' + document.querySelectorAll('.tabbar a').length") if not ok else "")
            check(bool(ok), f"offline: /{page} opens", why)
        ok = b.go(srv.url + "ko/japan-tax-refund.html", wait=0.8) and b.js("document.querySelectorAll('#st li').length >= 7 && document.title.includes('일본 면세 환급')")
        check(bool(ok), "offline: the Japan tax refund page opens and still works out the steps", b.last_error or "")
        ok = b.go(srv.url + "won/vi/", wait=0.8) and b.js("localStorage.removeItem('wad1'), true") and b.go(srv.url + "won/vi/", wait=0.8)
        r = b.js(WON_RUN) if ok else {}
        check(bool(ok) and r.get("board") == 5 and r.get("img") == 1350, "offline: the Seoul price game opens, plays and draws the picture", b.last_error or str(r)[:200])
        # The sweep above saved every page, so take one off the "phone" first (and empty the browser's own short-term cache).
        b.js("caches.keys().then(ks => Promise.all(ks.map(k => caches.open(k).then(c => c.delete(location.origin + '/zh-tw/taxi.html')))))")
        b.cmd("Network.clearBrowserCache")
        ok = b.go(srv.url + "zh-tw/taxi.html", wait=0.8) and b.js("location.pathname.endsWith('/') && !!document.querySelector('.app-toast') && document.querySelector('.app-toast').textContent.length > 10")
        check(bool(ok), "offline: a page that was never saved leads to the home page with an explanation")
        # Still offline, an update re-packs: a file whose bytes match the worker's hash comes from the old copy with no download; a changed one is not kept.
        up = b.js("""(async () => { const c = await caches.open((await caches.keys()).find(k => k.startsWith('emk-'))), o = await caches.open('emk-old');
          const ic = location.origin + '/icon-192.png', q = location.origin + '/qr.js';
          await o.put(ic, await c.match(ic)); await o.put(q, new Response('changed')); await c.delete(ic); await c.delete(q);
          const sw = (await navigator.serviceWorker.ready).active;
          await new Promise(r => { const f = e => { if (e.data && e.data.t === 'pack') { navigator.serviceWorker.removeEventListener('message', f); r(); } }; navigator.serviceWorker.addEventListener('message', f); sw.postMessage({ t: 'pack' }); });
          const got = [!!(await c.match(ic)), !!(await c.match(q))].join('|'); await caches.delete('emk-old'); return got; })()""")
        check(up == "true|false", "an update keeps unchanged files from the old offline copy without downloading; a changed file is not kept", up)

        # The browser cannot pretend to be an installed app, so the page is told it is one (the iOS flag app.js also reads).
        b.cmd("Page.addScriptToEvaluateOnNewDocument", source="Object.defineProperty(navigator, 'standalone', {value: true})")
        ok = b.go(srv.url + "taxi.html", wait=0.6) and b.js("document.documentElement.classList.contains('app')")
        check(bool(ok), "opened as an installed app: page runs in app mode")
        # First run of the installed app on a Japanese phone (nothing remembered yet): straight to Japanese, no English home to get past.
        b.cmd("Page.addScriptToEvaluateOnNewDocument", source="Object.defineProperty(navigator, 'language', {get: () => 'ja-JP'})")
        b.js("['emk-lang', 'wik-lang-dismiss'].forEach(k => localStorage.removeItem(k)); sessionStorage.removeItem('emk-go')")
        b.go(srv.url + "help.html?x=1#nr-h", wait=1.2)
        check(b.js("location.pathname + location.search + location.hash + '|' + localStorage.getItem('emk-lang')") == "/ja/help.html?x=1#nr-h|ja",
              "installed app, first run on a Japanese phone: opens in Japanese (same page, query and #part kept) and remembers it")
        b.js("localStorage.setItem('emk-lang', 'ja'); sessionStorage.removeItem('emk-go')")
        b.go(srv.url, wait=1.0)
        check(b.js("location.pathname") == "/ja/", "installed app opens in the language chosen last time")
        b.js("sessionStorage.removeItem('emk-go')"); b.go(srv.url + "help.html", wait=1.0)
        check(b.js("location.pathname") == "/ja/help.html", "an app shortcut opens in that language too")

        # Play app (marked here by hand; the real app is known by its android-app:// referrer): one rating ask on the third day of use.
        asked = "[...document.querySelectorAll('.app-toast')].some(t => t.textContent.includes('Google Play'))"
        b.js("localStorage.setItem('emk-play', '1'); localStorage.removeItem('emk-rated'); localStorage.setItem('emk-days', '[\"2026-01-01\"]')")
        b.go(srv.url + "ja/help.html", wait=3.6)
        check(not b.js("localStorage.getItem('emk-rated')") and not b.js(asked), "Play app: no rating ask before the third day of use")
        b.js("localStorage.setItem('emk-days', '[\"2026-01-01\", \"2026-01-02\"]')")
        b.go(srv.url + "ja/help.html", wait=3.6)
        check(b.js("localStorage.getItem('emk-rated') === '1'") and b.js(asked), "Play app: on the third day of use, one rating ask in the reader's language")
        b.go(srv.url + "ja/help.html", wait=3.6)
        check(not b.js(asked), "Play app: the rating ask is not shown again")
        b.go(srv.url + "ja/saved.html", wait=0.8)
        check(b.js("(document.getElementById('app-rate') || {}).textContent || ''").endswith("評価する (Google Play)"), "Play app: My trip keeps a rating button for later")
        if len(sys.argv) > 1: b.shot(sys.argv[1])
    finally:
        b.close(); srv.stop()
    print("\n" + ("ALL CHECKS PASSED" if not FAILS else f"{len(FAILS)} CHECK(S) FAILED"))
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
