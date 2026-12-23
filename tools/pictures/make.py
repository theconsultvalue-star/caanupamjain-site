"""Draws blog pictures from the 3D scenes in scenes.html.
Setup once: cd tools/pictures && npm ci ; pip install playwright pillow ; playwright install chromium (if missing)
Draft:  python tools/pictures/make.py 16 my-blog-name     -> tools/pictures/out/my-blog-name.png
Final:  python tools/pictures/make.py 72 my-blog-name     -> also writes static/images/my-blog-name.jpg"""
import base64, functools, http.server, io, pathlib, sys, threading
from PIL import Image
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parents[2]
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
n, names = int(sys.argv[1]), sys.argv[2:]
out = ROOT / "tools/pictures/out"; out.mkdir(exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
    g = b.new_page(); g.set_default_timeout(400000); g.on("pageerror", lambda e: print("ERROR", e))
    g.goto(f"http://127.0.0.1:{srv.server_port}/tools/pictures/scenes.html"); g.wait_for_function("window.ok")
    for k in names:
        w, h = (1400, 1100) if k == "hero" else (1200, 630)
        im = Image.open(io.BytesIO(base64.b64decode(g.evaluate(f"shoot({k!r},{w},{h},{n})").split(",")[1]))).convert("RGB")
        im.save(out / f"{k}.png")
        if n >= 60: im.save(ROOT / f"static/images/{k}.jpg", quality=90, subsampling=0)
        print("made", k, flush=True)
