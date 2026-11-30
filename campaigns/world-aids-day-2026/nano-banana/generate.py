"""Generate the World AIDS Day 2026 set with Nano Banana, then stamp the NHF logo and footer.

Usage:
  python3 generate.py                 # generate everything missing
  python3 generate.py p1-theme c2     # only ids starting with these prefixes
  python3 generate.py --stamp-only    # re-stamp existing raw images
  python3 generate.py --prompts-md    # write PROMPTS.md for pasting into the Gemini app

Key: GEMINI_API_KEY env var, or a network secret on generativelanguage.googleapis.com.
Model: NB_MODEL env var (default gemini-3-pro-image, i.e. Nano Banana Pro).
"""
import base64
import json
import os
import sys
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).parent))
from prompts import ALL, build_prompt  # noqa: E402

HERE = Path(__file__).parent
REPO = HERE.parents[2]
RAW = HERE / "raw"
OUT = HERE / "final"
LOGO = REPO / "public/logo/nhf-logo-512.png"
MODEL = os.environ.get("NB_MODEL", "gemini-3-pro-image")
FOOTER = "napoleonhealthcarefoundation.org   |   WhatsApp 0708 472 1554   |   #WorldAIDSDay"
NAVY = (16, 42, 67)
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def generate(item):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"
    body = {
        "contents": [{"parts": [{"text": build_prompt(item)}]}],
        "generationConfig": {
            "responseModalities": ["IMAGE"],
            "imageConfig": {"aspectRatio": item["aspect"], "imageSize": "2K"},
        },
    }
    headers = {"Content-Type": "application/json"}
    if os.environ.get("GEMINI_API_KEY"):
        headers["x-goog-api-key"] = os.environ["GEMINI_API_KEY"]
    req = urllib.request.Request(url, json.dumps(body).encode(), headers)
    with urllib.request.urlopen(req, timeout=300) as r:
        data = json.load(r)
    for part in data["candidates"][0]["content"]["parts"]:
        blob = part.get("inlineData") or part.get("inline_data")
        if blob:
            return base64.b64decode(blob["data"])
    raise RuntimeError(f"No image returned: {json.dumps(data)[:500]}")


def stamp(src, dst):
    im = Image.open(src).convert("RGB")
    w, h = im.size
    d = ImageDraw.Draw(im)

    # Logo on a white rounded badge in the reserved top-left corner.
    side = int(w * 0.15)
    pad = int(w * 0.03)
    badge = Image.new("RGB", (side, side), "white")
    logo = Image.open(LOGO).convert("RGB")
    inner = int(side * 0.86)
    logo.thumbnail((inner, inner), Image.LANCZOS)
    badge.paste(logo, ((side - logo.width) // 2, (side - logo.height) // 2))
    mask = Image.new("L", (side, side), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, side - 1, side - 1], radius=side // 6, fill=255)
    im.paste(badge, (pad, pad), mask)

    # Footer band with exact contact text.
    band = int(h * 0.07)
    d.rectangle([0, h - band, w, h], fill=NAVY)
    d.rectangle([0, h - band, w, h - band + max(2, h // 400)], fill=(200, 16, 46))
    size = int(band * 0.34)
    font = ImageFont.truetype(SANS, size)
    while d.textlength(FOOTER, font=font) > w * 0.94 and size > 10:
        size -= 1
        font = ImageFont.truetype(SANS, size)
    tw = d.textlength(FOOTER, font=font)
    d.text(((w - tw) / 2, h - band / 2), FOOTER, font=font, fill="white", anchor="lm")
    im.save(dst, "PNG", optimize=True)


def main():
    args = sys.argv[1:]
    if "--prompts-md" in args:
        lines = ["# Nano Banana prompts: World AIDS Day 2026", "",
                 "Paste each prompt into Gemini (Nano Banana Pro). Then run `python3 generate.py --stamp-only` "
                 "after saving outputs as raw/<id>.png, or add the logo and footer manually.", ""]
        for group, item in ALL:
            lines += [f"## {group}: {item['id']} ({item['aspect']})", "", "```", build_prompt(item), "```", ""]
        (HERE / "PROMPTS.md").write_text("\n".join(lines))
        print("wrote PROMPTS.md")
        return
    stamp_only = "--stamp-only" in args
    prefixes = [a for a in args if not a.startswith("--")]
    for group, item in ALL:
        if prefixes and not any(item["id"].startswith(p) for p in prefixes):
            continue
        (RAW / group).mkdir(parents=True, exist_ok=True)
        (OUT / group).mkdir(parents=True, exist_ok=True)
        raw = RAW / group / f"{item['id']}.png"
        if not stamp_only and (prefixes or not raw.exists()):
            print("generating", item["id"], flush=True)
            try:
                raw.write_bytes(generate(item))
            except Exception as e:  # keep going with the rest of the set
                print("  failed:", e, flush=True)
                continue
        if raw.exists():
            stamp(raw, OUT / group / f"nhf-wad2026-{item['id']}.png")
            print("  stamped", item["id"], flush=True)


if __name__ == "__main__":
    main()
