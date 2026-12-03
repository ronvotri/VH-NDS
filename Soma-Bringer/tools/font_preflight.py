#!/usr/bin/env python3
"""Audit CP018 glyph coverage and measure menu capacity with a provisional remap."""
import argparse
from collections import Counter
from functools import cache
import json
from pathlib import Path
import unicodedata
from zipfile import ZipFile

from menu_import import (
    ANALYSIS, PROJECT, build_menu, git_blob, load_baseline, load_canonical,
    prepare_text, require, sha256,
)


def source_private_codes(archive, manifest, menu_rows):
    with ZipFile(archive) as package:
        data = package.read(ANALYSIS + "candidate_translation.jsonl")
    require(sha256(data) == manifest["source"]["candidate_jsonl_sha256"],
            "Candidate JSONL SHA-256 does not match CP018")
    rows = [json.loads(line) for line in data.splitlines()]
    rows.extend(row for resource in menu_rows.values() for row in resource)
    used = set()
    for row in rows:
        decoded = bytes.fromhex(row["raw_hex"]).decode("cp932")
        used.update(char for char in decoded if "\ue000" <= char <= "\ue757")
    return used, len(rows)


def draft_texts(manifest):
    for entry in manifest["canonical"]:
        data = (PROJECT / entry["path"]).read_bytes()
        require(git_blob(data) == entry["git_blob_sha"], f'{entry["path"]}: wrong CP018 blob')
        lines = data.splitlines()
        require(len(lines) == entry["count"], f'{entry["path"]}: wrong record count')
        for line in lines:
            row = json.loads(line)
            if row["status"] == "keep_original":
                continue
            text = row["translation_vi"]
            require(unicodedata.is_normalized("NFC", text), "Non-NFC draft")
            require(all(unicodedata.category(char)[0] != "C" or char in "\r\n\t" for char in text),
                    "Unexpected control or private-use character in canonical draft")
            yield text


def assess(archive):
    manifest = json.loads((PROJECT / "handoff/MANIFEST.json").read_text(encoding="utf-8"))
    rows, baseline, stock_glyphs = load_baseline(archive, manifest)
    canonical_menu = load_canonical(manifest, rows)
    reserved, source_count = source_private_codes(archive, manifest, rows)

    @cache
    def stock_bytes(char):
        try:
            encoded = char.encode("cp932")
        except UnicodeEncodeError:
            return None
        if encoded.decode("cp932") != char:
            return None
        if char in "\r\n\t" or int.from_bytes(encoded, "big") in stock_glyphs:
            return encoded
        return None

    drafts = list(draft_texts(manifest))
    require(len(drafts) == manifest["counts"]["translation_drafts"], "Wrong CP018 draft count")
    counts = Counter(char for text in drafts for char in text if stock_bytes(char) is None)
    available = [
        char for codepoint in range(0xE000, 0xE758)
        if (char := chr(codepoint)) not in reserved
        and int.from_bytes(char.encode("cp932"), "big") not in stock_glyphs
    ]
    require(len(counts) <= len(available), "Insufficient provisional CP932 codes")
    forward = dict(zip(sorted(counts), available))
    mapped_bytes = {char: code.encode("cp932") for char, code in forward.items()}
    inverse = str.maketrans({code: char for char, code in forward.items()})

    def encode(text):
        return b"".join(mapped_bytes[char] if char in mapped_bytes else stock_bytes(char)
                        for char in text)

    for text in drafts:
        require(encode(text).decode("cp932").translate(inverse) == text, "Remap round-trip failed")

    menu_results = {}
    for resource, (_, records, original) in baseline.items():
        replacements = {}
        for row in rows[resource]:
            draft = canonical_menu.get((resource, row["index"]))
            if draft is None:
                continue
            status, _ = prepare_text(draft, row, stock_glyphs)
            if status != "keep_original":
                replacements[row["index"]] = encode(draft["translation_vi"])
        growth = sum(len(text) - len(records[index][0]) for index, text in replacements.items())
        # One trailing NUL is required even after consuming all reclaimable padding.
        free_after = len(records[-1][1]) - 1 - growth
        if free_after >= 0:
            build_menu(records, len(original), replacements)
        menu_results[resource] = {
            "drafts": len(replacements), "delta_bytes": growth,
            "final_padding_remaining_bytes_excluding_nul": free_after,
            "fixed_size_readback": free_after >= 0,
        }

    return {
        "status": "provisional_offline_only",
        "canonical_drafts_roundtripped": len(drafts),
        "source_records_checked_for_private_codes": source_count,
        "free_private_codes_in_observed_inputs": len(available),
        "missing_stock_glyphs": [
            {"char": char, "unicode": f"U+{ord(char):04X}", "hits": counts[char],
             "provisional_cp932_hex": mapped_bytes[char].hex().upper()}
            for char in forward
        ],
        "menu": menu_results,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="Unmodified CP018 source ZIP")
    args = parser.parse_args()
    try:
        report = assess(args.archive)
    except (ValueError, OSError) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
