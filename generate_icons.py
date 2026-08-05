#!/usr/bin/env python3
"""
Dan Duyser Digital -- favicon / app-icon generator.

Standardizes every favicon and app icon on ONE treatment: the full-color
cube mark (with the gold Define facet), centered on the warm cream
background (#F6F4EC), with ~13% safe padding -- matching the existing
assets/ddd-avatar-512.png. The dark-footer "reversed" mark is untouched;
this script only standardizes favicon/app-icon assets, per the brief.

Everything is generated from ONE vector master --
assets/ddd-mark-colour.svg -- never by upscaling a smaller raster. That
master is also what's embedded inline as MARK_COLOUR in build.py, so the
header/footer logo and every generated icon are guaranteed to match.

Tooling note: the brief asked for sharp (PNG resizing) plus png-to-ico or
ImageMagick (the .ico step). This machine has no network access to install
npm packages, so ImageMagick's `convert` does both jobs here instead --
same source, same output sizes, same one-pass-from-one-master approach,
just one tool instead of two. `convert`'s built-in SVG renderer was
spot-checked against this exact file (the <use>/matrix-transform pattern
some renderers botch) and reproduces it correctly.

Run: python3 generate_icons.py
"""

import os
import shutil
import subprocess
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")
MASTER_SVG = os.path.join(ASSETS, "ddd-mark-colour.svg")

CREAM = "#F6F4EC"

# The master's own coordinate system (viewBox="-94 -107 188 214" in
# ddd-mark-colour.svg / MARK_COLOUR in build.py).
MARK_W = 188
MARK_H = 214  # the taller dimension -- what padding is measured against

PAD_FRACTION = 0.135  # ~13.5%, inside the requested 12-15% range

# (filename, size in px)
RASTER_TARGETS = [
    ("favicon-16x16.png", 16),
    ("favicon-32x32.png", 32),
    ("favicon-48x48.png", 48),
    ("apple-touch-icon.png", 180),
    ("ddd-app-icon-192.png", 192),
    ("ddd-app-icon-512.png", 512),
    ("ddd-avatar-512.png", 512),
    ("ddd-avatar-1024.png", 1024),
]

# Files this standardization supersedes -- old mixed treatments (a
# transparent-background outline-only favicon at the wrong path, and an
# app icon size the new schema/manifest no longer reference).
SUPERSEDED = [
    os.path.join(ASSETS, "ddd-favicon-16.png"),
    os.path.join(ASSETS, "ddd-favicon-32.png"),
    os.path.join(ASSETS, "ddd-favicon-48.png"),
    os.path.join(ASSETS, "ddd-favicon.ico"),
    os.path.join(ASSETS, "ddd-app-icon-1024.png"),
]


def render_mark_on_cream(size, out_path, density=None):
    """One full-color mark, centered on a cream square, ~13.5% padding.
    Two-step composite so the source is never flattened onto anything but
    cream: render the transparent mark at the content-box size, lay a solid
    cream canvas under it, composite centered."""
    content = round(size * (1 - 2 * PAD_FRACTION))
    content = max(content, 1)
    d = density or max(384, size * 4)

    # Scratch files go in the system tmp dir, not next to the final asset:
    # the mounted outputs folder this repo lives in won't allow deleting or
    # renaming a file once written, so intermediates have to live somewhere
    # that actually supports cleanup.
    tmp_dir = tempfile.mkdtemp(prefix="ddd-icon-")
    tmp_mark = os.path.join(tmp_dir, "mark.png")
    tmp_canvas = os.path.join(tmp_dir, "canvas.png")
    try:
        subprocess.run(
            [
                "convert", "-background", "none", "-density", str(d),
                MASTER_SVG, "-resize", f"{content}x{content}", tmp_mark,
            ],
            check=True,
        )
        subprocess.run(
            ["convert", "-size", f"{size}x{size}", f"xc:{CREAM}", tmp_canvas],
            check=True,
        )
        subprocess.run(
            [
                "convert", tmp_canvas, tmp_mark, "-gravity", "center",
                "-composite", out_path,
            ],
            check=True,
        )
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


def write_favicon_svg():
    """Vector version of the same treatment: a cream square with the mark's
    own path data reused verbatim, just translated/scaled to sit inside a
    0-100 square viewBox with matching ~13.5% padding. Content copied
    directly from assets/ddd-mark-colour.svg -- same <defs>/<path>/<use>
    structure, so it stays a single source of truth for the drawing."""
    content_size = 100 * (1 - 2 * PAD_FRACTION)
    scale = content_size / MARK_H  # mark coords are centered on (0,0)
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="Dan Duyser Digital">
  <title>Dan Duyser Digital &#8212; favicon</title>
  <rect width="100" height="100" fill="{CREAM}"/>
  <g transform="translate(50,50) scale({scale:.6f})">
    <defs><path id="fav-d" fill-rule="evenodd" d="M10 8 H48 A42 42 0 0 1 48 92 H10 Z M32 30 H48 A20 20 0 0 1 48 70 H32 Z"/></defs>
    <g fill="none" stroke="#3E6350" stroke-width="14" stroke-linejoin="round">
      <path d="M0 -100 L87 -50 L87 50 L0 100 L-87 50 L-87 -50 Z"/>
      <path d="M0 0 L0 100"/>
      <path d="M-87 -50 L0 0 L87 -50"/>
    </g>
    <use href="#fav-d" fill="#3E6350" transform="matrix(0.6612,0.38,0,0.76,-76.56,-32)"/>
    <use href="#fav-d" fill="#3E6350" transform="matrix(0.6612,-0.38,0,0.76,10.44,6)"/>
    <use href="#fav-d" fill="#B49650" transform="matrix(0.6612,-0.38,0.6612,0.38,-66.12,-50)"/>
  </g>
</svg>
"""
    dest = os.path.join(ASSETS, "ddd-favicon.svg")
    with open(dest, "w", encoding="utf-8") as f:
        f.write(svg)
    print("wrote assets/ddd-favicon.svg")


def build_favicon_ico():
    """Multi-resolution favicon.ico at the REPO ROOT (build.py's build()
    copies it into public/ so it resolves at the deployed root, not just
    under /assets/)."""
    sizes = [16, 32, 48]
    pngs = [os.path.join(ASSETS, f"favicon-{s}x{s}.png") for s in sizes]
    dest = os.path.join(HERE, "favicon.ico")
    subprocess.run(["convert"] + pngs + [dest], check=True)
    print("wrote favicon.ico (root) from", ", ".join(f"{s}x{s}" for s in sizes))


def main():
    if not os.path.isfile(MASTER_SVG):
        raise SystemExit(f"master not found: {MASTER_SVG}")

    for filename, size in RASTER_TARGETS:
        out_path = os.path.join(ASSETS, filename)
        render_mark_on_cream(size, out_path)
        print("wrote", f"assets/{filename}", f"({size}x{size})")

    write_favicon_svg()
    build_favicon_ico()

    removed, kept = [], []
    for path in SUPERSEDED:
        if not os.path.isfile(path):
            continue
        try:
            os.remove(path)
            removed.append(os.path.basename(path))
        except PermissionError:
            # Some sandboxed/mounted filesystems allow create+write but not
            # unlink. Leave the file in place; it's unreferenced by any HTML
            # or manifest after this run either way, and packaging steps can
            # exclude it explicitly.
            kept.append(os.path.basename(path))
    if removed:
        print("removed superseded files:", ", ".join(removed))
    if kept:
        print("could not delete (filesystem doesn't allow unlink), now unreferenced:", ", ".join(kept))


if __name__ == "__main__":
    main()
