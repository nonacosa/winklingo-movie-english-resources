#!/usr/bin/env python3
"""Zero-dependency CLI inspector for Anki .apkg archives."""
from __future__ import annotations

import argparse
import html
import json
import re
import sqlite3
import sys
import tempfile
import zipfile
from pathlib import Path

SOUND_RE = re.compile(r"\[sound:([^\]]+)\]")
IMG_RE = re.compile(r'<img[^>]+src=["\']([^"\']+)["\']', re.I)
TAG_RE = re.compile(r"<[^>]+>")


def strip_html(raw: str) -> str:
    """Convert rich Anki HTML fields to single-line plain text."""
    text = TAG_RE.sub(" ", raw or "")
    return " ".join(html.unescape(text).split())


def inspect_archive(apkg_path: Path, preview: int) -> dict:
    """Inspect notes, cards, decks, and embedded media integrity in an .apkg file."""
    if not apkg_path.is_file():
        raise FileNotFoundError(f"Archive not found: {apkg_path}")

    with zipfile.ZipFile(apkg_path, "r") as zf:
        names = set(zf.namelist())
        db_name = next((c for c in ("collection.anki21", "collection.anki2") if c in names), None)
        if not db_name:
            raise RuntimeError("No readable SQLite collection found inside .apkg (zstd .anki21b unsupported)")

        media_map = json.loads(zf.read("media").decode("utf-8")) if "media" in names else {}
        missing_media_blobs = [v for k, v in media_map.items() if k not in names]
        media_names = set(media_map.values())

        with tempfile.TemporaryDirectory() as tmpdir:
            db_file = Path(tmpdir) / db_name
            db_file.write_bytes(zf.read(db_name))
            conn = sqlite3.connect(str(db_file))
            try:
                decks_raw, models_raw = conn.execute("SELECT decks, models FROM col LIMIT 1").fetchone()
                decks = [d.get("name", "") for d in json.loads(decks_raw).values() if d.get("name") != "Default"]
                models = {int(k): [f["name"] for f in v.get("flds", [])] for k, v in json.loads(models_raw).items()}
                notes = conn.execute("SELECT id, mid, flds, tags FROM notes ORDER BY id").fetchall()
                card_count, extra_ord = conn.execute(
                    "SELECT count(*), coalesce(sum(case when ord <> 0 then 1 else 0 end), 0) FROM cards"
                ).fetchone()
            finally:
                conn.close()

        unreferenced = 0
        samples = []
        for idx, (_nid, mid, raw_flds, tags) in enumerate(notes):
            parts = raw_flds.split("\x1f")
            for part in parts:
                for ref in SOUND_RE.findall(part) + IMG_RE.findall(part):
                    if ref not in media_names:
                        unreferenced += 1
            if idx < preview:
                field_names = models.get(mid, [])
                row = {}
                for pos, val in enumerate(parts):
                    key = field_names[pos] if pos < len(field_names) else f"field_{pos}"
                    clean = strip_html(SOUND_RE.sub("", val))
                    if clean:
                        row[key] = clean[:120] + ("..." if len(clean) > 120 else "")
                if tags.strip():
                    row["tags"] = tags.strip()
                samples.append(row)

    audio_cnt = sum(1 for name in media_names if name.lower().endswith((".mp3", ".ogg", ".wav", ".m4a")))
    image_cnt = sum(1 for name in media_names if name.lower().endswith((".jpg", ".jpeg", ".png", ".webp")))

    return {
        "file": apkg_path.name,
        "size_mb": round(apkg_path.stat().st_size / (1024 * 1024), 2),
        "decks": decks,
        "notes": len(notes),
        "cards": int(card_count),
        "extra_ord_cards": int(extra_ord),
        "media_total": len(media_names),
        "media_audio": audio_cnt,
        "media_images": image_cnt,
        "missing_media_blobs": missing_media_blobs,
        "missing_field_refs": unreferenced,
        "samples": samples,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Inspect Anki .apkg notes, cards, and media integrity")
    parser.add_argument("apkg", type=Path, help="Path to .apkg file")
    parser.add_argument("--preview", type=int, default=2, help="Number of sample notes to show (default: 2)")
    parser.add_argument("--strict", action="store_true", help="Exit 1 if missing media or extra ord!=0 cards exist")
    args = parser.parse_args()

    report = inspect_archive(args.apkg, max(0, args.preview))
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if args.strict and (report["missing_media_blobs"] or report["missing_field_refs"] or report["extra_ord_cards"]):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
