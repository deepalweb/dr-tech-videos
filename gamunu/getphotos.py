# Download chosen Commons files (1200 px) to photos/<key>.jpg and write photos/credits.json.
import json, re, time, urllib.request, urllib.parse
UA = {"User-Agent": "VideoResearchScript/1.0 (educational short videos)"}
PICK = {
 "statue1": "File:Dutugemunu, Sri Lanka - panoramio.jpg",
 "statue2": "File:King Dutugemunu.jpg",
 "queen": "File:Queen Viharamahadevi.jpg",
 "tissa": "File:Tissamaharama dagoba.jpg",
 "ola": "search:Ola manuscript on medical subjects, Sri Lanka, 19th century",
 "honey": "File:Honeycomb (PSF).png",
 "calf": "File:Sri Lankan elephant (Elephas maximus maximus) calf 4 yrs.jpg",
 "rice": "File:A bowl of rice.jpg",
 "river": "File:Menik River in Yala National Park 2023-03-11-1.jpg",
 "sea": "File:Golden sand & Sea wave of Kirinda Sea Sri Lanka.jpg",
 "ruwan": "File:Ruwanwelisaya Stupa Anuradhapura.jpg",
 "flag": "File:Flag of King Dutugemunu.png",
 "oldsculpt": "search:Sculpturen op het complex van de stoepa Ruwanwelisaya",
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
