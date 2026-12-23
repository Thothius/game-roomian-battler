"""Import an avatar drop folder into assets/images/avatars as pfp_NNN.webp.

Pipeline per image:
  - skip non-images (e.g. Filmora .wfp project files) and unreadable files
  - dedupe by content hash (exact byte-identical copies dropped)
  - center-crop to square, resize to 320x320, encode webp q85

Output ids are sequential with zero-padded 3-digit numbering
(pfp_001, pfp_002, ...). Numbering continues after the highest existing
pfp_NNN in the target dir, so repeat drops never collide or renumber.

Usage (from anywhere):
    python tools/import_avatar_drop.py "C:\\Users\\saare\\Desktop\\avatars"
    python tools/import_avatar_drop.py <dropdir> --dry     # preview only
    python tools/import_avatar_drop.py <dropdir> --prefix pfp --start 1

Prints a manifest mapping source file -> avatar id (the registry edit in
lib/utils/asset_paths.dart is manual — keep ids in import order).
"""

import argparse
import hashlib
import os
import re
import sys

from PIL import Image

SIZE = 320
QUALITY = 85
IMG_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".gif"}


def center_crop_square(im):
    w, h = im.size
    side = min(w, h)
    left = (w - side) // 2
    top = (h - side) // 2
    return im.crop((left, top, left + side, top + side))


def next_free_index(outdir, prefix):
    highest = 0
    for f in os.listdir(outdir):
        m = re.fullmatch(rf"{re.escape(prefix)}_(\d+)\.webp", f)
        if m:
            highest = max(highest, int(m.group(1)))
    return highest + 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dropdir", help="folder with the dropped avatar images")
    ap.add_argument(
        "--out",
        default=os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "..",
            "gungeon_mate",
            "assets",
            "images",
            "avatars",
        ),
        help="output avatar dir (default: repo assets/images/avatars)",
    )
    ap.add_argument("--prefix", default="pfp")
    ap.add_argument("--start", type=int, default=None,
                    help="first index (default: continue after highest existing)")
    ap.add_argument("--dry", action="store_true", help="scan + report only")
    args = ap.parse_args()

    outdir = os.path.normpath(args.out)
    if not os.path.isdir(args.dropdir):
        raise SystemExit(f"drop dir not found: {args.dropdir}")
    if not args.dry:
        os.makedirs(outdir, exist_ok=True)

    # Stable import order: alphabetical by filename.
    sources = sorted(
        f
        for f in os.listdir(args.dropdir)
        if os.path.splitext(f)[1].lower() in IMG_EXTS
    )
    skipped_nonimage = sorted(
        f
        for f in os.listdir(args.dropdir)
        if os.path.splitext(f)[1].lower() not in IMG_EXTS
        and os.path.isfile(os.path.join(args.dropdir, f))
    )

    idx = args.start if args.start is not None else next_free_index(outdir, args.prefix)
    seen_hashes = {}
    manifest = []
    dupes = []
    unreadable = []

    for fname in sources:
        path = os.path.join(args.dropdir, fname)
        data = open(path, "rb").read()
        h = hashlib.md5(data).hexdigest()
        if h in seen_hashes:
            dupes.append((fname, seen_hashes[h]))
            continue
        try:
            im = Image.open(path).convert("RGB")
        except Exception as e:
            unreadable.append((fname, str(e)))
            continue
        seen_hashes[h] = fname
        im = center_crop_square(im)
        if im.size != (SIZE, SIZE):
            im = im.resize((SIZE, SIZE), Image.LANCZOS)
        avid = f"{args.prefix}_{idx:03d}"
        out = os.path.join(outdir, f"{avid}.webp")
        if not args.dry:
            im.save(out, "WEBP", quality=QUALITY, method=6)
        manifest.append((fname, avid))
        idx += 1

    # Post-verify: every written file opens and is 320x320 webp.
    verify_failures = []
    if not args.dry:
        for _, avid in manifest:
            out = os.path.join(outdir, f"{avid}.webp")
            try:
                with Image.open(out) as im:
                    if im.size != (SIZE, SIZE) or im.format != "WEBP":
                        verify_failures.append(avid)
            except Exception:
                verify_failures.append(avid)

    print(f"drop:        {args.dropdir}")
    print(f"out:         {outdir}")
    print(f"imported:    {len(manifest)} ({manifest[0][1]}..{manifest[-1][1]})" if manifest else "imported:    0")
    print(f"dupes skip:  {len(dupes)}")
    for fname, orig in dupes:
        print(f"  DUPE {fname} == {orig}")
    print(f"non-images:  {len(skipped_nonimage)} {skipped_nonimage}")
    if unreadable:
        print(f"unreadable:  {len(unreadable)}")
        for fname, err in unreadable:
            print(f"  UNREADABLE {fname}: {err}")
    if verify_failures:
        print(f"VERIFY FAILED: {verify_failures}")
        sys.exit(1)
    if not args.dry and manifest:
        print("verify:      all outputs open as 320x320 webp OK")
    print()
    print("registry lines for lib/utils/asset_paths.dart:")
    print(",\n".join(f"  '{avid}'" for _, avid in manifest) + ",")


if __name__ == "__main__":
    main()
