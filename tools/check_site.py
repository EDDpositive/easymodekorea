"""Checks the built site without a browser. Run from the repo root after a build:
    python tools/check_site.py
Covers what the app experience depends on: every page is app-ready, the offline list is complete,
the manifest and the Android link file are valid, all five languages have the app pages, and no
link inside the site is broken. Exit code 0 means every check passed.
"""
import hashlib, json, os, re, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "src"))
import app_shell as A  # noqa: E402

LANG_DIRS = ["", "ja/", "zh-tw/", "zh-cn/", "vi/"]
FAILS = []
rd = lambda rel: open(os.path.join(ROOT, rel), encoding="utf-8").read()
has = lambda rel: os.path.exists(os.path.join(ROOT, rel))
sm_text = lambda: rd("sitemap.xml")


def check(ok, label, detail=""):
    print(("PASS  " if ok else "FAIL  ") + label + (f"  ({detail})" if detail and not ok else ""))
    if not ok: FAILS.append(label)


def png_size(rel):
    b = open(os.path.join(ROOT, rel), "rb").read(24)
    return f"{int.from_bytes(b[16:20], 'big')}x{int.from_bytes(b[20:24], 'big')}"


def main():
    # Text: every language has every string, so nothing falls back to English.
    en = A.T["en"]
    bad = [f"{l}:{k}" for l, t in A.T.items() for k in en if k not in t or not t[k]] + [l for l, t in A.T.items() if len(t["privacy_body"]) != len(en["privacy_body"])]
    check(set(A.T) == {"en", "ja", "zh-tw", "zh-cn", "vi"} and not bad, "app text exists in all five languages", ", ".join(bad[:6]))

    # Offline list: every file named in the worker exists.
    sw = rd("sw.js")
    pre = json.loads(re.search(r"const PRE=(\[[^\]]*\]);", sw).group(1))
    files = [p.split("?")[0] if not p.endswith("/") else (p if p != "./" else "") + "index.html" for p in pre]
    missing = [f for f in files if not has(f)]
    check(not missing, f"all {len(pre)} files in the offline list exist", ", ".join(missing[:6]))
    # Updates keep unchanged files from the phone's old pack only if each file's hash in the worker is current (a page edited after the build would stay old).
    import build as B  # noqa: E402
    h = re.search(r"const H='([0-9a-f]*)';", sw)
    stale = [p for i, p in enumerate(pre) if not missing and (not h or h.group(1)[i * 8:i * 8 + 8] != B.served_hash(p))]
    check(h and len(h.group(1)) == 8 * len(pre) and not stale, "the worker's file hashes match the files (rebuild after editing a page)", ", ".join(stale[:6]))
    pages = [f for f in files if f.endswith(".html")]
    need = [d + n for d in LANG_DIRS for n in ("index.html", "phrases.html", "saved.html", "help.html", "privacy.html", "search.json")]
    check(not [n for n in need if n not in files], "app pages and search index are in the offline list for every language")

    # Every page is app-ready.
    css_v, app_v = re.search(r"style\.css\?v=(\w+)", sw).group(1), re.search(r"app\.js\?v=(\w+)", sw).group(1)
    probs = []
    for f in pages:
        if f == "hosts.html": continue  # hand-written page for hosts
        h = rd(f)
        tabs = re.search(r'<nav class="tabbar".*?</nav>', h, re.S)
        if 'rel="manifest" href="/manifest.webmanifest"' not in h: probs.append(f + ": no manifest link")
        if "[[+2" in h or "[[-2" in h: probs.append(f + ": a dated-phrase marker shows as text")
        if f"app.js?v={app_v}" not in h or f"style.css?v={css_v}" not in h: probs.append(f + ": stale script or stylesheet link")
        if "window.EMK=" not in h: probs.append(f + ": no app settings")
        if not tabs or tabs.group(0).count("<a ") != 4 or tabs.group(0).count('aria-current="page"') > 1: probs.append(f + ": bottom tabs wrong")
    check(not probs, f"{len(pages) - 1} pages have the manifest, shared script and bottom tabs", "; ".join(probs[:4]))
    # The site-wide [data-show] and [data-copy] handlers bind every element that carries them, so on a section or form every tap inside became a show or copy (#66, #67).
    wrap = [f"{f}: <{t}>" for f in pages for t in re.findall(r'<(\w+)\b[^>]*?\sdata-(?:show|copy)="', rd(f)) if t != "button"]
    check(not wrap, "only buttons carry data-show or data-copy", "; ".join(wrap[:4]))

    # Links inside the site resolve.
    broken = []
    for f in pages:
        base = os.path.dirname(f)
        for href in re.findall(r'href="([^"#?]+)(?:[#?][^"]*)?"', rd(f)):
            if re.match(r"^(https?:|mailto:|tel:|sms:|//)", href): continue
            t = href.lstrip("/") if href.startswith("/") else os.path.normpath(os.path.join(base, href)).replace("\\", "/")
            t = "" if t == "." else t
            if not (has(t) and not os.path.isdir(os.path.join(ROOT, t)) or has(os.path.join(t, "index.html"))): broken.append(f"{f} -> {href}")
    check(not broken, "no broken links inside the site", "; ".join(broken[:4]))

    # 30차: the install-worthy screens. Every sentence exists in five languages, every dated item has a source, and nothing on them can send data.
    sys.path.insert(0, os.path.join(ROOT, "src"))
    import moments as M, trouble as TR  # noqa: E402
    import ast
    five = {"en", "ja", "zh-tw", "zh-cn", "vi"}; gaps = []
    def walk(o, at):
        if isinstance(o, dict):
            if "en" in o and all(isinstance(v, str) for v in o.values()):
                if set(o) != five or not all(v.strip() for v in o.values()): gaps.append(at)
            else: [walk(v, f"{at}.{k}") for k, v in o.items()]
        elif isinstance(o, (list, tuple)): [walk(v, f"{at}[{i}]") for i, v in enumerate(o)]
    for n in ("SOS", "SOS_WHAT", "SOS_HELP_M", "ALLERGY", "AVOID", "FOOD_ANS", "CARD", "REFUSED", "RF", "DAYS", "TM", "MOS_LABEL"): walk(getattr(M, n), n)
    for iid, st, w, text, src, d, link, cond in M.DAYS:
        if any(not k.startswith("guide:") and k not in M.SRC and k not in TR.SRC for k in src): gaps.append("source of " + iid)
        if any(not k.startswith("guide:") for k in src) and not d: gaps.append("date of " + iid)
    js = rd("src/moments_js.py")
    send = [w for w in ("fetch(", "XMLHttpRequest", "sendBeacon", "WebSocket", "new Image", "http://", "https://") if w in js.replace("/^http/", "")]
    bad = [f"{d}{n}.html" for d in LANG_DIRS for n in ("sos", "refused", "my-card") if not has(f"{d}{n}.html") or f'"{d}{n}.html"' not in rd("sw.js")]
    for d in LANG_DIRS:
        sos = rd(d + "sos.html")
        if not all(s in sos for s in ('href="tel:119"', 'href="tel:112"', 'href="tel:+82-2-1330"', 'id="sos-find"', 'href="sms:119"')): bad.append(d + "sos.html calls")
        if sos.count('class="ck"') < 3: bad.append(d + "sos.html dates")
        if not all(x in rd(d + "index.html") for x in ('href="sos.html"', 'href="refused.html"', 'href="my-card.html"', 'id="trip-now"')): bad.append(d + "index.html row")
        if 'href="sos.html"' not in rd(d + "help.html") or 'id="days"' not in rd(d + "saved.html"): bad.append(d + "help/trip")
    check(not gaps and not send and not bad, "SOS, Refused, food card, trip mode: five languages, dated and sourced, offline, and their scripts send nothing", "; ".join(gaps[:3] + send + bad[:3]))

    # The repo is public: the owner's given name, romanised name, PC account and private mail name must not come back (docs say 운영자).
    # Only the first five hex digits of each hash stand here, so the names cannot be read back out of this file.
    gone = {"43274", "0e75b", "75bf2", "49a69", "758e4"}; seen = {}
    for f in subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True).stdout.decode("utf-8").split("\0"):
        if not re.search(r"\.(md|py|html|js|json|css|txt|xml|yml|ps1|webmanifest)$", f) or not has(f): continue
        t = open(os.path.join(ROOT, f), encoding="utf-8", errors="ignore").read()
        for w in {w[i:i + 2] for w in re.findall(r"[가-힣]{2,}", t) for i in range(len(w) - 1)} | set(re.findall(r"[a-z0-9]{5,}", t.lower())): seen.setdefault(w, f)
    named = sorted({f for w, f in seen.items() if hashlib.sha256(w.encode()).hexdigest()[:5] in gone})
    check(not named, "no personal name or private account stands in the public repo", ", ".join(named[:5]))

    # Search index per language.
    idx_ok = all(len(json.loads(rd(d + "search.json"))["faq"]) > 20 and len(json.loads(rd(d + "search.json"))["cards"]) > 20 for d in LANG_DIRS)
    check(idx_ok, "search index has questions and Korean cards in every language")

    # Sitemap: public pages in, the personal page out.
    sm = rd("sitemap.xml")
    check(all(f"easymodekorea.com/{d}{n}</loc>" in sm for d in LANG_DIRS for n in ("phrases.html", "help.html", "privacy.html")) and "saved.html" not in sm
          and all('content="noindex"' in rd(d + "saved.html") for d in LANG_DIRS), "sitemap lists cards, help and privacy; My trip stays out of search")

    # What sets the site apart from an AI answer: dated facts, sources and logged changes, readable by people and machines.
    slugs = re.findall(r"easymodekorea\.com/([a-z0-9-]+)\.html\): .+\(checked \d{4}-\d\d-\d\d\)", rd("llms.txt"))
    full = rd("llms-full.txt")
    check(len(slugs) >= 21 and all(f"URL: https://easymodekorea.com/{s}.html" in full for s in slugs) and "Sources" in full and "Rule changes logged" in rd("llms.txt"),
          "llms.txt lists every guide with its answer and check date; llms-full.txt has each guide's text and sources", f"{len(slugs)} guides")
    # The change log as a feed per language: valid Atom, one entry per logged change, each pointing at a page that exists, listed in robots.txt.
    import xml.etree.ElementTree as ET
    from data_extra import X as XC
    probs = []
    for d in ("", "ja/", "zh-tw/", "zh-cn/", "vi/"):
        try:
            es = ET.fromstring(rd(d + "changes.xml").encode("utf-8")).findall("{http://www.w3.org/2005/Atom}entry")
            hrefs = [x.find("{http://www.w3.org/2005/Atom}link").get("href").replace("https://easymodekorea.com/", "") for x in es]
            if len(es) != len(XC["en"]["changes"]) or not all(os.path.exists(os.path.join(ROOT, h)) for h in hrefs): probs.append(d or "en")
        except Exception as ex: probs.append(f"{d or 'en'}: {ex}")
        if f"Sitemap: https://easymodekorea.com/{d}changes.xml" not in rd("robots.txt") or 'type="application/atom+xml" href="changes.xml"' not in rd(d + "changes.html"): probs.append(f"{d or 'en'} not linked")
    check(not probs, "change log feeds: one Atom feed per language, every change in it, each linking a real page, listed in robots.txt", ", ".join(probs))
    probs = []
    for d in LANG_DIRS:
        g = rd(d + "ktx-train-booking.html"); h = rd(d + "index.html")
        if '"lastReviewed"' not in g or '"citation"' not in g: probs.append(d + "guide: no lastReviewed/citation in JSON-LD")
        if 'class="changed"' not in g: probs.append(d + "guide: no change block")
        if 'class="trust-line"' not in h: probs.append(d + "home: no trust line")
        if 'id="setup"' not in rd(d + "taxi.html"): probs.append(d + "taxi: no setup choice")
        if 'id="places"' not in rd(d + "saved.html"): probs.append(d + "My trip: no places list")
    check(not probs, "guides show what changed, how they were checked and a setup choice; home shows the trust line (all languages)", "; ".join(probs[:4]))

    # Trouble flows and the holiday table: five languages, every sourced step dated, every source a real link.
    import trouble as TR
    iso = re.compile(r"\d{4}-\d\d-\d\d$")
    probs = []
    for f in TR.FLOWS:
        for s in f["steps"]:
            if set(s["t"]) != set(TR.L5) or not all(s["t"].values()): probs.append(f["id"] + ": step text missing a language")
            if bool(s["src"]) != bool(s["d"]) or (s["d"] and not iso.match(s["d"])): probs.append(f["id"] + ": a step has a source without a date, or a date without a source")
            probs += [f["id"] + ": unknown source " + k for k in s["src"] if not k.startswith("guide:") and k not in TR.SRC]
        for d in LANG_DIRS:
            page = d + f["slug"] + ".html"
            if not has(page): probs.append("missing " + page); continue
            h = rd(page)
            if h.count('class="fact-src"') < 2 or '"lastReviewed"' not in h or '"HowTo"' not in h or 'class="sayrow"' not in h: probs.append(page + ": steps, dates or cards missing")
            if page not in files: probs.append(page + ": not in the offline list")
    probs += [k + ": source is not an https link" for k, (_n, u) in TR.SRC.items() if not u.startswith("https://")]
    for a in TR.ALERTS:
        if not (iso.match(a["from"]) and iso.match(a["to"]) and a["from"] <= a["to"]): probs.append(a["id"] + ": dates")
        if any(set(p["t"]) != set(TR.L5) or not p["src"] or any(k not in TR.SRC for k in p["src"]) for p in a["points"]): probs.append(a["id"] + ": a point lacks a language or a source")
    for d in LANG_DIRS:
        if 'id="alerts-data"' not in rd(d + "index.html") or 'id="trip-from"' not in rd(d + "saved.html"): probs.append(d + ": holiday alerts or trip dates missing")
        if 'id="pack"' not in rd(d + "saved.html") or 'id="share-make"' not in rd(d + "saved.html") or 'class="glist flows"' not in rd(d + "help.html"): probs.append(d + ": offline pack, sharing or help hub missing")
    check(not probs, f"{len(TR.FLOWS)} trouble flows and {len(TR.ALERTS)} holiday alerts: all languages, every sourced step dated, on the offline list", "; ".join(probs[:4]))
    check("qr.js" in pre and all(f["slug"] in rd("llms.txt") for f in TR.FLOWS), "share code script is in the offline list; llms.txt lists the trouble flows")

    # Korea Ready check: five languages, built only from dated answers; anything added carries a date and a source, or neither.
    probs = []
    for d in LANG_DIRS:
        page = d + "ready.html"
        if not has(page): probs.append("missing " + page); continue
        h = rd(page)
        data = json.loads(re.search(r'<script type="application/json" id="ready-data">(.*?)</script>', h, re.S).group(1).replace("<\\/", "</"))
        if page not in files or f"easymodekorea.com/{page}</loc>" not in sm: probs.append(page + ": not in the offline list or the sitemap")
        if len(data["tasks"]) < 5 or not all(iso.match(t["d"]) and len(t["v"]) >= 3 for t in data["tasks"]): probs.append(page + ": an app answer has no check date or lacks a setup")
        for k, x in data["x"].items():
            if bool(x.get("d")) != bool(x.get("src")) or (x.get("d") and not iso.match(x["d"])): probs.append(f"{page}: step {k} has a date without a source, or a source without a date")
        for t in data["tasks"]:
            nc = t.get("nc")
            if nc and not (iso.match(nc["d"]) and nc["src"][1].startswith("https://") and nc["t"]): probs.append(f"{page}: 'needs check' note on {t['id']} lacks a date or a source")
        if not all(v for v in data["t"].values()): probs.append(page + ": empty text")
        if re.search(r'<input[^>]+type="(text|search|email|tel)"', h.split('id="ready"')[1].split('id="ready-data"')[0]): probs.append(page + ": the check asks for typing")
        for g in ("index.html", "saved.html", "taxi.html", "foreign-card-declined-korea.html"):
            if 'class="ready-cta" href="ready.html"' not in rd(d + g): probs.append(d + g + ": no way into the Ready check")
    check(not probs and "ready.html" in rd("llms.txt"), "Korea Ready check: all languages, taps only, every added fact dated and sourced, reachable from home, My trip, guides and flows", "; ".join(probs[:4]))

    # Search pages (31차): five languages, Korean only on the cards and in the label words a fact quotes, every fact sourced and dated, each page reachable inside the site, no two titles alike.
    import landing as LD, moments as MO
    probs = []; titles = {}
    def five(o, at):
        if isinstance(o, dict) and set(o) >= set(TR.L5):
            probs.extend(f"{at}: {l} empty or has Korean in it" for l in TR.L5 if not o[l] or (re.search("[가-힣]", o[l]) and ".facts" not in at))
        elif isinstance(o, dict): [five(v, f"{at}.{k}") for k, v in o.items()]
        elif isinstance(o, (list, tuple)): [five(v, at) for v in o]
    for p in LD.FOOD:
        five(p, p["slug"])
        if not all(re.search("[가-힣]", c["ko"]) for c in [p["main"]] + p["more"] + p["ask"]): probs.append(p["slug"] + ": a card has no Korean")
        if not set(p["pick"].split(",")) <= {a[0] for a in MO.ALLERGY + MO.AVOID}: probs.append(p["slug"] + ": picks a food the food card does not have")
        probs += [p["slug"] + ": unknown source " + f["src"] for f in p["facts"] if f["src"] not in LD.SRC and f["src"] not in MO.SRC]
    five(LD.NONUM, LD.NONUM["slug"]); five(LD.T, "text")
    probs += [k + ": source is not an https link" for k, (_n, u) in LD.SRC.items() if not u.startswith("https://")]
    for d in LANG_DIRS:
        for s in LD.SLUGS:
            page = d + s + ".html"
            if not has(page): probs.append("missing " + page); continue
            h = rd(page); ti = re.search("<title>(.*?)</title>", h).group(1)
            if ti in titles: probs.append(f"{page}: same title as {titles[ti]}")
            titles[ti] = page
            if page not in files or f"easymodekorea.com/{page}</loc>" not in sm: probs.append(page + ": not in the offline list or the sitemap")
            if '"FAQPage"' not in h or '"lastReviewed"' not in h or h.count('rel="alternate"') < 5: probs.append(page + ": structured data or language links missing")
            if f'href="{s}.html"' not in rd(d + ("refused.html" if s == LD.NONUM["slug"] else "my-card.html")): probs.append(page + ": no link to it inside the site")
    check(not probs and all(s in rd("llms.txt") for s in LD.SLUGS), f"{len(LD.SLUGS)} search pages: all languages, sourced, linked, on the offline list, no two titles alike", "; ".join(probs[:4]))

    # Entry rules by passport and holidays 2027 (33차): five languages, no Korean in the text, every source in the one table,
    # the 22 exempt passports inside the official list, each page on the offline list and the sitemap and reachable inside the site.
    import entry as EN
    probs = []
    five(EN.T, "entry text"); five(EN.HT, "holiday text"); five(EN.STAY, "stay"); five(EN.NAME, "names"); five(EN.HN, "holiday names")
    probs += [f"entry source {k} not in trouble.SRC" for ks in EN.SRCS.values() for k in ks if k not in TR.SRC]
    if not (set(EN.EXEMPT) <= set(EN.KETA) and len(EN.EXEMPT) == 22 and len(EN.DAYS) == 24): probs.append("exempt list or holiday count wrong")
    for k in ("exempt", "keta", "gbx", "cn", "visa"):
        for age in ("u18", "mid", "o65"):
            for trip in ("visit", "air", "out"):
                v, s, rows = EN.answer(k, age, trip)
                if s not in ("ok", "warn", "bad") or v not in EN.T or not all(x in EN.T and x in EN.SRCS for _l, x in rows): probs.append(f"answer {k}/{age}/{trip}")
    entry_slug = next(sl for tid, sl, _ in __import__("data").TASK_META if tid == "entry")
    for d in LANG_DIRS:
        pages = [EN.SLUG, EN.HOL_SLUG] + [EN.page_of(k) for _i, k in EN.TOP]
        for s in pages:
            page = d + s + ".html"
            if not has(page): probs.append("missing " + page); continue
            h = rd(page); ti = re.search("<title>(.*?)</title>", h).group(1)
            if ti in titles: probs.append(f"{page}: same title as {titles[ti]}")
            titles[ti] = page
            if page not in files or f"easymodekorea.com/{page}</loc>" not in sm: probs.append(page + ": not in the offline list or the sitemap")
            if '"lastReviewed"' not in h or 'class="fact-src"' not in h or h.count('rel="alternate"') < 5: probs.append(page + ": check date, sources or language links missing")
        if f'href="{EN.SLUG}.html"' not in rd(d + entry_slug + ".html"): probs.append(d + ": the K-ETA guide does not link the passport check")
        if not all(f'href="{EN.page_of(k)}.html"' in rd(d + EN.SLUG + ".html") for _i, k in EN.TOP): probs.append(d + ": the passport check does not link every country page")
        if f'href="{EN.HOL_SLUG}.html"' not in rd(d + "saved.html") or not has(d + EN.HOL_SLUG + ".ics"): probs.append(d + ": holiday page not linked from My trip, or no calendar file")
        if 'id="en-data"' not in rd(d + EN.SLUG + ".html"): probs.append(d + ": passport check has no data")
    check(not probs and EN.SLUG in rd("llms.txt") and EN.HOL_SLUG in rd("llms.txt"), f"passport check, {len(EN.TOP)} passport pages and holidays 2027: five languages, sourced and dated, linked, offline, no two titles alike", "; ".join(probs[:4]))

    # Emergency alert page and the home "Right now" strip.
    import kalert as KA
    texts = list(KA.T.values()) + list(KA.NOW.values()) + KA.KINDS + [x for _i, _k, n, pts, _s, _c in KA.TYPES for x in [n] + pts]
    probs = [str(t)[:30] for t in texts if set(t) != {"en", "ja", "zh-tw", "zh-cn", "vi"} or not all(t.values())]
    probs += [f"{i}: unknown source {s}" for i, _k, _n, _p, ss, _c in KA.TYPES for s in ss if s not in KA.SRC]
    for d in LANG_DIRS:
        page = d + KA.SLUG + ".html"
        if not has(page): probs.append("missing " + page); continue
        h = rd(page)
        if page not in files or f"easymodekorea.com/{page}</loc>" not in sm: probs.append(page + ": not in the offline list or the sitemap")
        if '"lastReviewed"' not in h or h.count('class="fact-src"') < len(KA.TYPES) + 2 or h.count('rel="alternate"') < 5: probs.append(page + ": check date, sources or language links missing")
        if KA.PLAY.replace("&", "&amp;") not in h or 'href="sos.html"' not in h: probs.append(page + ": no hand-off to the safety app or to SOS")
        if f'href="{KA.SLUG}.html"' not in rd(d + "help.html"): probs.append(d + ": Help does not link the alert page")
        if 'id="now"' not in rd(d + "index.html") or 'id="now-data"' not in rd(d + "index.html"): probs.append(d + ": home has no Right now strip")
    check(not probs and KA.SLUG in rd("llms.txt"), "emergency alert page: five languages, every alert type sourced and dated, linked from Help, offline; home has the Right now strip", "; ".join(probs[:4]))

    # Web manifest.
    m = json.loads(rd("manifest.webmanifest")); probs = []
    for k in ("id", "name", "short_name", "start_url", "scope", "display", "icons", "theme_color", "background_color"):
        if not m.get(k): probs.append("missing " + k)
    if m.get("display") != "standalone" or m.get("start_url") != "/": probs.append("display or start_url")
    for ic in m["icons"] + [i for s in m.get("shortcuts", []) for i in s["icons"]] + m.get("screenshots", []):
        rel = ic["src"].lstrip("/")
        if not has(rel): probs.append("missing " + rel)
        elif png_size(rel) != ic["sizes"]: probs.append(f"{rel} is {png_size(rel)}, manifest says {ic['sizes']}")
    purposes = {i.get("purpose") for i in m["icons"]}
    if not {"any", "maskable"} <= purposes or not any(i["sizes"] == "192x192" for i in m["icons"]) or not any(i["sizes"] == "512x512" for i in m["icons"]): probs.append("icon set incomplete")
    if any(not has(s["url"].lstrip("/").split("#")[0]) for s in m.get("shortcuts", [])): probs.append("shortcut target missing")
    if len(m.get("screenshots", [])) < 2 or len({s["sizes"] for s in m["screenshots"]}) != 1: probs.append("screenshots")
    check(not probs, "web manifest is complete (icons, shortcuts, screenshots)", "; ".join(probs[:4]))

    # Android: link file and wrapper settings agree with each other and with the manifest.
    links = json.loads(rd(".well-known/assetlinks.json")); probs = []
    for entry in links:
        if entry["target"]["package_name"] != A.PACKAGE_ID: probs.append("package name")
        probs += [fp for fp in entry["target"]["sha256_cert_fingerprints"] if not re.fullmatch(r"([0-9A-F]{2}:){31}[0-9A-F]{2}", fp)]
    check(isinstance(links, list) and not probs, "Android link file (assetlinks.json) is valid", "; ".join(probs[:3]))
    if has("android/twa-manifest.json"):
        tw = json.loads(rd("android/twa-manifest.json"))
        ok = (tw["packageId"] == A.PACKAGE_ID and tw["host"] == "easymodekorea.com" and tw["startUrl"] == m["start_url"] and tw["backgroundColor"].lower() == m["background_color"].lower()
              and tw["themeColor"].lower() == m["theme_color"].lower() and tw["display"] == "standalone" and not tw.get("enableNotifications"))
        check(ok, "Android wrapper settings match the web manifest")

    # Play listing: every language within Play's limits, and the count written next to each line is the real one.
    if has("store/listing.md"):
        ls = rd("store/listing.md").replace("\r\n", "\n")
        rows = re.findall(r"\*\*(App name|Short description)\*\* \((\d+)\): `([^`]+)`", ls)
        fulls = re.findall(r"\*\*Full description\*\*\n\n```\n(.*?)\n```", ls, re.S)
        bad = [t for k, n, t in rows if int(n) != len(t) or len(t) > (30 if k == "App name" else 80)] + [t[:30] for t in fulls if len(t) > 4000]
        check(len(rows) == 10 and len(fulls) == 5 and not bad, "Play listing: five languages, every text within Play's limits", "; ".join(bad[:3]))
    # Release notes: each "## " version has one block per listing language (a tag with no listing may be refused when pasting), each under 480 so it fits Play's 500 even if line breaks count twice.
    if has("store/release-notes.md"):
        secs = [s for s in re.split(r"\n(?=## )", rd("store/release-notes.md").replace("\r\n", "\n")) if s.startswith("## ")]
        rn = []
        for s in secs:
            notes = re.findall(r"<([a-zA-Z-]+)>\n(.*?)\n</\1>", s, re.S); head = s.split("\n")[0]
            if sorted(k for k, _ in notes) != sorted(["en-US", "ja-JP", "zh-TW", "zh-CN", "vi"]): rn.append(f"{head}: {[k for k, _ in notes]}")
            rn += [f"{head}: {k} too long" for k, t in notes if len(t) + t.count("\n") > 480]
        check(secs and not rn, "Play release notes: every version has the five listing languages, each under 480 characters", "; ".join(rn))

    # The signing script shows Korean text; Windows PowerShell only reads that right from UTF-8 with a BOM.
    check(open(os.path.join(ROOT, "android", "sign-aab.ps1"), "rb").read(3) == bytes([0xEF, 0xBB, 0xBF]), "signing script is saved as UTF-8 with BOM")

    # Link previews: every page in the sitemap names a picture that exists, is 1200x630, and is in the page's own language
    # (the old single og.png showed empty boxes for 日本語 and 中文 on every page).
    probs = []
    for loc in re.findall(r"<loc>https://easymodekorea\.com/([^<]*)</loc>", sm_text()):
        f = loc + "index.html" if loc == "" or loc.endswith("/") else loc
        m = re.search(r'<meta property="og:image" content="https://easymodekorea\.com/([^"]+)"', rd(f))
        top = f.split("/")[0]; want = f"og-{top}.png" if top in ("ja", "zh-tw", "zh-cn", "vi") else "og-ko.png" if f == "hosts.html" else "og.png"
        if not m or not has(m.group(1)) or png_size(m.group(1)) != "1200x630": probs.append(f"{f}: {m.group(1) if m else 'none'}")
        elif m.group(1).startswith("og") and m.group(1) != want: probs.append(f"{f}: {m.group(1)}, should be {want}")
    check(not probs, "every page has a link-preview picture in its own language", "; ".join(probs[:3]))

    # No signing keys or app packages in the repo.
    tracked = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True).stdout.split("\n")
    secrets = [f for f in tracked if re.search(r"\.(jks|keystore|p12|pfx|aab|apk)$", f)]
    check(not secrets, "no signing keys or app packages are committed", ", ".join(secrets))

    print("\n" + ("ALL CHECKS PASSED" if not FAILS else f"{len(FAILS)} CHECK(S) FAILED"))
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
