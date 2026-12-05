"""Weekly visits per page and where they came from (docs/traffic-roadmap.md, "측정").
With GOATCOUNTER_TOKEN: GoatCounter API, pages and referrers. Without it: the public counter, pages only.
Run: python tools/goatcounter_report.py [--days 7] [--out report.md] | --selftest"""
import argparse, concurrent.futures as cf, datetime, json, os, re, sys, urllib.error, urllib.parse, urllib.request
from pathlib import Path

SITE = "https://eddpositive.goatcounter.com"
ROOT = Path(__file__).resolve().parent.parent


def get(url, token=None):
    h = {"User-Agent": "emk-report", "Content-Type": "application/json"}
    if token:
        h["Authorization"] = "Bearer " + token
    return json.loads(urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=30).read())


def site_paths(xml):
    return sorted({urllib.parse.urlsplit(u).path or "/" for u in re.findall(r"<loc>([^<]+)</loc>", xml)})


def api_report(token, q):
    hits = get(f"{SITE}/api/v0/stats/hits?{q}&limit=100", token)["hits"]
    refs = get(f"{SITE}/api/v0/stats/toprefs?{q}&limit=50", token)["stats"]
    pages = [(h["path"], h["count"]) for h in hits if not h.get("event")]
    events = [(h["path"], h["count"]) for h in hits if h.get("event")]
    return pages, events, [(r["name"] or "(direct)", r["count"]) for r in refs]


def public_count(p, q):
    try:
        return int(get(f"{SITE}/counter/{urllib.parse.quote(p, safe='/')}.json?{q}")["count"])
    except urllib.error.HTTPError as e:
        if e.code == 404:  # the public counter answers 404 for a page with no visits yet
            return 0
        raise


def public_report(q):
    paths = site_paths((ROOT / "sitemap.xml").read_text(encoding="utf-8"))
    one = lambda p: (p, public_count(p, q))
    with cf.ThreadPoolExecutor(4) as ex:  # GoatCounter allows 4 requests a second
        return [x for x in ex.map(one, paths) if x[1]], [], None


def table(title, rows):
    rows = sorted(rows, key=lambda r: -r[1])
    return [f"### {title} ({sum(c for _, c in rows)})", "| | |", "|---|---|"] + [f"| {n} | {c} |" for n, c in rows] + [""]


def selftest():
    xml = "<url><loc>https://easymodekorea.com/</loc></url><url><loc>https://easymodekorea.com/ja/sos.html</loc></url>"
    assert site_paths(xml) == ["/", "/ja/sos.html"], site_paths(xml)
    assert table("t", [("a", 1), ("b", 3)])[3] == "| b | 3 |"
    print("selftest ok")


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--days", type=int, default=7)
    a.add_argument("--out", default="")
    a.add_argument("--selftest", action="store_true")
    a = a.parse_args()
    if a.selftest:
        sys.exit(selftest())
    end = datetime.date.today()
    start = end - datetime.timedelta(days=a.days)
    q = urllib.parse.urlencode({"start": start.isoformat(), "end": end.isoformat()})
    token = os.environ.get("GOATCOUNTER_TOKEN", "").strip()
    pages, events, refs = api_report(token, q) if token else public_report(q)
    out = [f"## EMK visits {start} to {end} ({'API' if token else 'public counter, no referrers: add GOATCOUNTER_TOKEN'})", ""]
    out += table("Pages", pages) + (table("Help-done taps (events)", events) if events else []) + (table("Came from", refs) if refs else [])
    text = "\n".join(out)
    print(text)
    if a.out:
        Path(a.out).write_text(text + "\n", encoding="utf-8")
