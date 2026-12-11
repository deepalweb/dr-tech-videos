# Download chosen Commons files (1200 px) to photos/<key>.jpg and write photos/credits.json.
import json, re, time, urllib.request, urllib.parse
UA = {"User-Agent": "VideoResearchScript/1.0 (educational short videos)"}
PICK = {
 "tapmap": "File:Map of Taprobana (1574).jpg",
 "world": "File:PtolemyWorldMap.jpg",
 "ceymap": "File:Map of Ceylon made in 1702.jpg",
 "tea": "File:Sri Lanka, Tea plantations, Nuwara Eliya, Picking tea leaves.jpg",
 "label": "search:Rood papieren label VAN NELLE CEYLON THEE peccothee",
 "ship": "File:Maqamat 5847, f.119v- maqama 39 Abu Zayd and al-Harith sailing.jpg",
 "book": "search:Frontespizio Peregrinaggio di tre giovani figliuoli del re di Serendippo",
 "walpole": "File:Horace Walpole.jpg",
 "beach": "File:Kalpitiya Beach.jpg",
}
def api(p):
    p.update(format="json", action="query"); time.sleep(3)
    with urllib.request.urlopen(urllib.request.Request("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(p), headers=UA), timeout=60) as r: return json.load(r)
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
