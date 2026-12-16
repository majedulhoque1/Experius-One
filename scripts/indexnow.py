"""Tell IndexNow search engines (Bing, Yandex, Seznam, Naver) which pages changed. Bing's index also feeds
ChatGPT search and Microsoft Copilot, so this is how a new or updated page gets noticed fast.

Run AFTER Vercel has deployed the change:
  python scripts/indexnow.py                         dry run: list what would be sent
  python scripts/indexnow.py --send                  submit every URL in sitemap.xml
  python scripts/indexnow.py --send /insights/x /work/y   submit only these paths

It refuses to send unless https://experius.xyz/<key>.txt is live and holds the key (the key is public by design).
Submit a page when it is new or meaningfully changed, not on every deploy.
"""
import json
import pathlib
import re
import sys
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from build import INDEXNOW_KEY, SITE_URL  # noqa: E402

HOST = SITE_URL.split("://", 1)[1]
KEY_URL = f"{SITE_URL}/{INDEXNOW_KEY}.txt"


def sitemap_urls():
    return re.findall(r"<loc>([^<]+)</loc>", (ROOT / "sitemap.xml").read_text(encoding="utf-8"))


def key_is_live():
    try:
        with urllib.request.urlopen(KEY_URL, timeout=15) as r:
            return r.read().decode("utf-8").strip() == INDEXNOW_KEY
    except urllib.error.URLError:
        return False


def main(argv):
    send = "--send" in argv
    paths = [a for a in argv if a.startswith("/")]
    urls = [SITE_URL + p for p in paths] if paths else sitemap_urls()
    print(f"{len(urls)} URL(s):", *urls, sep="\n  ")
    if not send:
        print("\nDry run. Add --send to submit.")
        return 0
    if not key_is_live():
        print(f"\nStopped: {KEY_URL} is not live or does not match. Deploy first.")
        return 1
    body = json.dumps({"host": HOST, "key": INDEXNOW_KEY, "keyLocation": KEY_URL, "urlList": urls}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body, method="POST",
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print(f"\nIndexNow answered {r.status} (200 or 202 means accepted).")
            return 0
    except urllib.error.HTTPError as e:
        print(f"\nIndexNow refused: {e.code} {e.reason}. 403 = key not found; 422 = URL not on {HOST}; 429 = too many.")
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
