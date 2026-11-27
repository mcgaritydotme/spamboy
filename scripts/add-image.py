#!/usr/bin/env python3
"""Prepare an image for the site: rotate, resize, strip metadata, save.

Usage: add-image.py SOURCE SLUG NAME [--max PIXELS]
"""
import argparse
import re
import sys
from pathlib import Path

from PIL import Image, ImageOps

try:  # iPhone HEIC support
    from pillow_heif import register_heif_opener
    register_heif_opener()
except ImportError:
    pass

ROOT = Path(__file__).resolve().parent.parent


def clean(text):
    out = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    if not out:
        sys.exit(f"Unusable name: {text!r}")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("source")
    ap.add_argument("slug")
    ap.add_argument("name")
    ap.add_argument("--max", type=int, default=2000, help="longest edge in pixels")
    args = ap.parse_args()

    img = Image.open(args.source)
    fmt = img.format
    animated = getattr(img, "is_animated", False)
    ext = {"PNG": "png", "GIF": "gif"}.get(fmt, "jpg")
    if animated and ext != "gif":
        sys.exit("Animated non-GIF images aren't supported.")

    dest = ROOT / "public" / "img" / clean(args.slug) / f"{clean(args.name)}.{ext}"
    if dest.exists():
        sys.exit(f"Already exists: {dest.relative_to(ROOT)}")

    if animated:
        # Resizing would drop frames, so animations are re-saved at full size.
        dest.parent.mkdir(parents=True, exist_ok=True)
        img.info.pop("comment", None)
        img.save(dest, save_all=True)
        size = img.size
    else:
        icc = img.info.get("icc_profile")  # keeps iPhone wide-gamut colour
        out = ImageOps.exif_transpose(img)
        out.thumbnail((args.max, args.max), Image.LANCZOS)
        if ext == "jpg":
            if out.mode in ("RGBA", "LA", "P"):
                rgba = out.convert("RGBA")
                out = Image.new("RGB", rgba.size, "white")
                out.paste(rgba, mask=rgba.split()[3])
            elif out.mode != "RGB":
                out, icc = out.convert("RGB"), None
        out.info = {k: v for k, v in out.info.items() if k == "transparency"}
        dest.parent.mkdir(parents=True, exist_ok=True)
        opts = {"quality": 82, "optimize": True} if ext == "jpg" else {"optimize": True}
        if icc:
            opts["icc_profile"] = icc
        out.save(dest, exif=b"", **opts) if ext != "gif" else out.save(dest)
        size = out.size

    web = "/" + dest.relative_to(ROOT / "public").as_posix()
    print(f"{web}  {size[0]}x{size[1]}  {dest.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
