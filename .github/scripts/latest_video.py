# 닥터마이미 최신 롱폼(쇼츠 제외)을 링크 페이지 추천 영상 자리에 넣는다
import re, sys, html, urllib.request, xml.etree.ElementTree as ET
FEED = "https://www.youtube.com/feeds/videos.xml?playlist_id=UULFFiY5DbV-2U7p3Ls8O2jWIA"  # UULF = 롱폼만
NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015"}
req = urllib.request.Request(FEED, headers={"User-Agent": "Mozilla/5.0"})
root = ET.fromstring(urllib.request.urlopen(req, timeout=30).read())
e = root.find("a:entry", NS)
if e is None: sys.exit("no entry")
vid = e.find("yt:videoId", NS).text.strip()
t = e.find("a:title", NS).text or ""
t = re.split(r"[｜|]", t)[0]                                   # 「｜」 뒤 키워드 나열은 뺌
t = re.sub(r"[\U0001F000-\U0001FAFF☀-➿️]", "", t)  # 이모지 뺌
t = re.sub(r"\s+", " ", t).strip()
if not re.fullmatch(r"[A-Za-z0-9_-]{11}", vid): sys.exit("bad id")
p = "index.html"; s = open(p, encoding="utf-8").read()
n = re.subn(r'(<button class="vid-f" type="button" data-id=")[^"]+(">\s*<img src="https://i\.ytimg\.com/vi/)[^/]+(/maxresdefault\.jpg")', rf"\g<1>{vid}\g<2>{vid}\g<3>", s)
s2, c1 = n
s2, c2 = re.subn(r'(<p class="vid-t">)[^<]*(</p>)', lambda m: m.group(1) + html.escape(t, quote=False) + m.group(2), s2)
if c1 != 1 or c2 != 1: sys.exit(f"markers not found {c1} {c2}")
if s2 != s:
    open(p, "w", encoding="utf-8").write(s2); print("updated", vid, t)
else:
    print("same", vid)
