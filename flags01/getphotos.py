# Download chosen Commons files (1200 px) to photos/<key>.jpg and write photos/credits.json.
import json, re, time, urllib.request, urllib.parse, urllib.error
UA = {"User-Agent": "VideoResearchScript/1.0 (educational short videos)"}
PICK = {
 "portugal": "search:Flag of Portugal 1521 svg",
 "voc": "search:Flag of the Dutch East India Company svg",
 "uk": "File:Flag of the United Kingdom.svg",
 "ceyensign": "search:Flag of Ceylon 1875 1948 svg",
 "lion": "search:Flag of the Kingdom of Kandy svg",
 "lionphoto": "File:Photograph of the flag of the Kandyan Kingdom.jpg",
 "cey48": "search:Flag of Ceylon 1948 1951 svg",
 "perera": "File:E. W. Perera.jpg",
 "chelsea": "File:Royal Hospital Chelsea south front.JPG",
}
def api(p):
    p.update(format="json", action="query")
    for wait in (3, 20, 45, 90):
        time.sleep(wait)
        try:
            with urllib.request.urlopen(urllib.request.Request("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(p), headers=UA), timeout=60) as r: return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
    raise SystemExit("rate limited")
cred = {}
for k, t in PICK.items():
    if t.startswith("search:"):
        d = api({"list": "search", "srsearch": t[7:], "srnamespace": 6, "srlimit": 1}); t = d["query"]["search"][0]["title"]
    d = api({"titles": t, "prop": "imageinfo", "iiprop": "url|extmetadata", "iiurlwidth": 1200, "iiextmetadatafilter": "LicenseShortName|Artist"})
    ii = list(d["query"]["pages"].values())[0]["imageinfo"][0]; m = ii["extmetadata"]
    url = ii.get("thumburl") or ii["url"]; ext = ".png" if url.lower().endswith(".png") else ".jpg"
    time.sleep(2); urllib.request.urlretrieve(urllib.request.Request(url, headers=UA).full_url, f"photos/{k}{ext}") if False else open(f"photos/{k}{ext}", "wb").write(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90).read())
    cred[k] = {"file": t[5:], "license": m["LicenseShortName"]["value"], "author": re.sub("<[^>]+>", "", m.get("Artist", {}).get("value", "")).strip(), "page": ii["descriptionurl"], "local": f"photos/{k}{ext}"}
    print(k, "|", cred[k]["file"][:60], "|", cred[k]["license"], "|", cred[k]["author"][:40])
json.dump(cred, open("photos/credits.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
