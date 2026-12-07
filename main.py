"""Astral Age Sprint entrypoint (program/v1, standard library only).

Copies the sheet of 8 stills (keyframes.jpg, made from video.mp4 with
the exact commands in the competition rules) to /output/entry.png and
prints that path. The video itself (video.mp4) is built by build_video.py
from the entry's own generated stills and synthesized soundtrack.
"""
import os
import shutil

out = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")
shutil.copyfile(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "keyframes.jpg"),
    out,
)
print(out)
