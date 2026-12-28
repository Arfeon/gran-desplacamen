"""Build the standalone Pages upload with Python 3 and FFmpeg (libwebp).

Run python scripts/build_pages.py. Upload only the resulting ZIP to Pages.
"""
import base64
import hashlib
from pathlib import Path
import re
import subprocess
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "web"
OUTPUT = ROOT / "dist"
BACKGROUNDS = "barri factory office square school pipes wood".split()
SPRITES = "desks people workers".split()
SCRIPTS = "translations i18n simulation conversations lives story factory office street trades future market signals save game".split()
STYLES = "style factory office street trades market".split()


def compress(name, target, *options):
    subprocess.run([
        "ffmpeg", "-nostdin", "-v", "error", "-i", str(SOURCE / (name + ".png")),
        "-map_metadata", "-1", "-frames:v", "1", *options, str(target),
    ], check=True)


def security_headers(hashes):
    csp = (
        "default-src 'none'; script-src " + " ".join(hashes) + "; "
        "script-src-attr 'none'; style-src 'self'; style-src-attr 'none'; "
        "img-src 'self'; connect-src 'none'; object-src 'none'; "
        "base-uri 'none'; frame-ancestors 'none'; form-action 'none'"
    )
    if len(csp) > 1900:
        raise ValueError("CSP exceeds the Pages header budget")
    return f"""/*
  Content-Security-Policy: {csp}
  X-Content-Type-Options: nosniff
  X-Frame-Options: DENY
  Referrer-Policy: no-referrer
  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=()
  Cross-Origin-Opener-Policy: same-origin
  Cross-Origin-Resource-Policy: same-origin
/
  Cache-Control: no-cache
/index.html
  Cache-Control: no-cache
/404.html
  Cache-Control: no-cache
/assets/*
  Cache-Control: public, max-age=31536000, immutable
"""


def build():
    OUTPUT.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=OUTPUT) as tmp:
        folder = Path(tmp)
        for name in BACKGROUNDS + SPRITES:
            options = ["-lossless", "1", "-pix_fmt", "bgra"] if name in SPRITES else ["-quality", "92"]
            compress(name, folder / (name + ".webp"), "-c:v", "libwebp", "-compression_level", "6", *options)
        compress("barri", folder / "share.jpg", "-q:v", "3")
        assets = {p.name: p.read_bytes() for p in sorted(folder.iterdir())}
    assets["favicon.svg"] = (SOURCE / "favicon.svg").read_bytes()
    for filename in [s + ".js" for s in SCRIPTS] + [s + ".css" for s in STYLES]:
        text = (SOURCE / filename).read_text(encoding="utf-8")
        assets[filename] = text.replace(".png", ".webp").encode()

    # Each complete release has one immutable directory. CSS and dynamic
    # trade-room URLs resolve relative to their sibling files.
    digest = hashlib.sha256()
    for name, data in assets.items():
        digest.update(name.encode() + b"\0" + hashlib.sha256(data).digest())
    version = digest.hexdigest()[:16]
    prefix = f"assets/{version}/"
    files = {prefix + name: data for name, data in assets.items()}
    hashes = []

    def asset_tag(match):
        attr, name = match.groups()
        data = assets[name]
        tag = f'{attr}="{prefix}{name}"'
        if name.endswith((".js", ".css")):
            sri = "sha384-" + base64.b64encode(hashlib.sha384(data).digest()).decode()
            tag += f' integrity="{sri}"'
            if name.endswith(".js"):
                hashes.append("'" + sri + "'")
        return tag

    for page in ("index.html", "404.html"):
        html = (SOURCE / page).read_text(encoding="utf-8")
        html = html.replace("/barri.png", "/" + prefix + "share.jpg").replace(".png", ".webp")
        html = re.sub(r'(src|href)="/?([\w.-]+)(?:\?v=\d+)?"', asset_tag, html)
        if page == "404.html":
            html = html.replace('href="assets/', 'href="/assets/')
        files[page] = html.encode()
    if len(hashes) != len(SCRIPTS):
        raise ValueError("Missing or unexpected scripts in the release")
    files["_headers"] = security_headers(hashes).encode()
    package = OUTPUT / f"vapor-{version}.zip"
    with zipfile.ZipFile(package, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for name, data in files.items():
            archive.writestr(name, data)
    print(package, len(files), "files;", sum(map(len, files.values())), "bytes")


if __name__ == "__main__":
    build()
