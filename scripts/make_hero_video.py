#!/usr/bin/env python3
"""Turn an animated GIF (or video) into small web clips for the site.

    pixi run -e media hero-video SOURCE NAME [--width 1280] [--crf 32] [--fps 6.67]
    (SOURCE: a GIF/video, or an image sequence such as frames/%04d.png with --fps)

Writes docs/assets/video/NAME.mp4 (H.264) and NAME.webm (VP9), muted and
loop-friendly, plus a NAME.jpg poster (first frame, used for reduced motion
and before the video loads). Target: under 2 MB per clip; raise --crf to shrink.
Only use footage that is already public (published papers, public datasets),
and add its credit in mkdocs.yml / on the page.
"""
from __future__ import annotations

import argparse
import subprocess
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "docs" / "assets" / "video"


def run(*args: str) -> None:
    subprocess.run(["ffmpeg", "-v", "error", "-y", *args], check=True)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("source")
    ap.add_argument("name")
    ap.add_argument("--width", type=int, default=1280)
    ap.add_argument("--crf", type=int, default=32)
    ap.add_argument("--limit-mb", type=float, default=2.0, help="size budget per file (the home hero may use more)")
    ap.add_argument("--max-seconds", type=float, default=None, help="keep only the first N seconds")
    ap.add_argument("--mp4-crf", type=int, default=None, help="H.264 quality (default: crf - 6)")
    ap.add_argument("--denoise", action="store_true", help="light temporal denoise (noisy raw microscopy compresses much better)")
    ap.add_argument("--crop", default=None, help="ffmpeg crop=W:H:X:Y applied before scaling, e.g. 505:528:0:0")
    ap.add_argument("--fps", type=float, default=None,
                    help="input frame rate for an image sequence, e.g. frames/%%04d.png")
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    pre = (f"crop={a.crop}," if a.crop else "") + ("hqdn3d=2.5:2.5:9:9," if a.denoise else "")
    vf = f"{pre}scale={a.width}:-2:flags=lanczos,format=yuv420p"
    mp4, webm, jpg = (OUT / f"{a.name}.{ext}" for ext in ("mp4", "webm", "jpg"))
    src = ["-framerate", str(a.fps), "-i", a.source] if a.fps else ["-i", a.source]
    if a.max_seconds:
        src = ["-t", str(a.max_seconds), *src]
    limit = a.limit_mb * 1024 * 1024
    run(*src, "-an", "-vf", vf, "-c:v", "libx264", "-preset", "slow",
        "-crf", str(a.mp4_crf if a.mp4_crf is not None else a.crf - 6), "-movflags", "+faststart", str(mp4))
    run(*src, "-an", "-vf", vf, "-c:v", "libvpx-vp9", "-b:v", "0",
        "-crf", str(a.crf + 8), "-row-mt", "1", str(webm))
    run(*src, "-vf", f"{pre}scale={a.width}:-2", "-ss", "3", "-frames:v", "1", "-q:v", "4", str(jpg))
    ok = True
    for f in (mp4, webm, jpg):
        size = f.stat().st_size
        flag = "" if size <= limit else f"  <-- over {a.limit_mb:g} MB, raise --crf or lower --width"
        ok &= size <= limit
        print(f"{f.relative_to(OUT.parents[2])}: {size / 1048576:.2f} MB{flag}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
