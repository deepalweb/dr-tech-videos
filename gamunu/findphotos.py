# Search Wikimedia Commons; print title, licence, author, size for free-licence images.
import json, sys, re, time, urllib.request, urllib.parse, urllib.error
UA = {"User-Agent": "VideoResearchScript/1.0 (educational short videos)"}
def api(params):
    params.update(format="json", action="query")
    for wait in (0, 10, 30, 60):
        time.sleep(wait or 2)
        try:
            with urllib.request.urlopen(urllib.request.Request("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params), headers=UA), timeout=40) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
    raise SystemExit("rate limited")
OK = re.compile(r"^(CC0|Public domain|PD|CC BY(-SA)? \d)", re.I)
for q in sys.argv[1:]:
    d = api({"generator": "search", "gsrsearch": q + " filetype:bitmap", "gsrnamespace": 6, "gsrlimit": 12, "prop": "imageinfo", "iiprop": "extmetadata|size", "iiextmetadatafilter": "LicenseShortName|Artist"})
    print("##", q)
    for p in sorted(d.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 0)):
        ii = p["imageinfo"][0]; m = ii.get("extmetadata", {})
        lic = m.get("LicenseShortName", {}).get("value", "?"); art = re.sub("<[^>]+>", "", m.get("Artist", {}).get("value", "?"))[:40]
        if OK.match(lic): print(f"  {p['title'][5:][:70]} | {lic} | {art} | {ii['width']}x{ii['height']}")
