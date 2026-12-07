"""Astral Age Sprint entrypoint (program/v1, standard library only).

Copies the sheet of 8 stills (keyframes.jpg, made from video.mp4 with
the exact commands in the competition rules) to /output/entry.png and
prints that path. The video itself (video.mp4) is built by build_video.py
from the entry's own generated stills and synthesized soundtrack.
"""
import hashlib
import os
import shutil

# Pin of the sheet this entry was built and checked against: the exact
# keyframes.jpg the builder verified by eye (8 sharp stills, no text or
# black frames). If the sheet on disk ever differs, fail loudly instead
# of handing in a sheet that is not the video's own.
ENTRY_SHA256 = "8a503ab7cf0ecdd3d0741641ee3a7711c06fc188905b43eb5236b0f62ddf3e6b"


def _sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


sheet = os.path.join(os.path.dirname(os.path.abspath(__file__)), "keyframes.jpg")
if _sha256(sheet) != ENTRY_SHA256:
    raise SystemExit("keyframes.jpg does not match ENTRY_SHA256; refusing to hand in a different sheet")

out = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")
shutil.copyfile(sheet, out)
if _sha256(out) != ENTRY_SHA256:
    raise SystemExit("copied entry.png does not match ENTRY_SHA256")
print(out)
