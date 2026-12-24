# Zjistí, kdo na YouTube streamuje, a zapíše to do live.json
import json, re, urllib.request

HANDLES = ["@RayvexMC", "@H0nz1sCz"]

def fetch(handle):
    req = urllib.request.Request(f"https://www.youtube.com/{handle}/live", headers={
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
        "Accept-Language": "en", "Cookie": "SOCS=CAI"})
    return urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "ignore")

def parse(html):
    m = re.search(r'<link rel="canonical" href="https://www\.youtube\.com/watch\?v=([\w-]{11})"', html)
    if m and '"isLiveNow":true' in html:
        return m[1]
    return ""

result = {}
for handle in HANDLES:
    try:
        html = fetch(handle)
        if "ytInitialData" not in html:
            raise ValueError("YouTube did not return a normal page")
        result[handle] = parse(html)
        print(handle, "LIVE " + result[handle] if result[handle] else "offline")
    except Exception as e:
        result[handle] = None  # nepodařilo se zjistit
        print(handle, "ERROR", e)

with open("live.json", "w") as f:
    json.dump(result, f)
