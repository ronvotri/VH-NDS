#!/usr/bin/env python3
"""Verify CP018 menu inputs and build a fixed-size structured-menu smoke test."""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import re
import struct
from tempfile import TemporaryDirectory
import unicodedata
from zipfile import ZipFile

PROJECT = Path(__file__).resolve().parents[1]
ANALYSIS = "Soma_Bringer_Japan_Ban_Giao/analysis/"
MENU = "handoff/canonical/structured-menu.jsonl"
HEADER = b"\x04\x00\x04\x00"
CREDITS = "data/menu/credit.dat"
CONTROL = re.compile(
    r"<[^<>\r\n]{1,80}>|%(?:\d+\$)?[-+#0 ']*\d*(?:\.\d+)?[a-zA-Z%]|[\r\n\t]"
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def git_blob(data):
    return hashlib.sha1(f"blob {len(data)}\0".encode("ascii") + data).hexdigest()


def menu_tables(data):
    require(len(data) >= 8 and data.startswith(HEADER), "Invalid menu header")
    count, = struct.unpack_from("<H", data, 4)
    table_end = 6 + 2 * count
    require(count > 0 and table_end < len(data), "Invalid menu table size")
    offsets = struct.unpack_from(f"<{count}H", data, 6)
    require(offsets[0] == table_end, "First menu pointer must follow the table")
    records = []
    for start, end in zip(offsets, (*offsets[1:], len(data))):
        require(start < end <= len(data), "Invalid menu pointer range")
        raw, marker, zeros = data[start:end].partition(b"\0")
        require(marker and not any(zeros), "Invalid menu terminator or padding")
        records.append((raw, marker + zeros))
    return records


def build_menu(records, size, replacements):
    require(0 < len(records) <= 65535, "Invalid menu record count")
    require(all(0 <= index < len(records) for index in replacements), "Unknown menu index")
    result = bytearray(HEADER + struct.pack("<H", len(records)))
    result.extend(b"\0" * (2 * len(records)))
    for index, (original, padding) in enumerate(records):
        require(len(result) <= 65535, "Menu pointer exceeds u16")
        struct.pack_into("<H", result, 6 + 2 * index, len(result))
        raw = replacements.get(index, original)
        require(b"\0" not in raw, "Menu text contains NUL")
        result.extend(raw)
        if replacements and index == len(records) - 1:
            # Keep the resource size fixed by taking space only from its final padding.
            spare = size - len(result)
            require(spare >= 1, "Menu exceeds its original size")
            result.extend(b"\0" * spare)
        else:
            result.extend(padding)
    require(len(result) == size, "Menu size does not match baseline")
    readback = menu_tables(result)
    for index, (raw, padding) in enumerate(records):
        require(readback[index][0] == replacements.get(index, raw), "Menu payload readback failed")
        if not replacements or index != len(records) - 1:
            require(readback[index][1] == padding, "Menu padding readback failed")
    return bytes(result)


def load_baseline(archive, manifest):
    with archive.open("rb") as source:
        require(sha256(source.read()) == manifest["source"]["archive_sha256"],
                "Source ZIP SHA-256 does not match CP018")
        source.seek(0)
        with ZipFile(source) as package:
            source_rows = package.read(ANALYSIS + "menu_translation.jsonl")
            reports = json.loads(package.read(ANALYSIS + "menu_validation.json"))
            font = json.loads(package.read(ANALYSIS + "font_report.json"))
            inner = json.loads(package.read(ANALYSIS + "inner_manifest.json"))
    require(sha256(source_rows) == manifest["source"]["structured_menu_jsonl_sha256"],
            "Structured menu JSONL SHA-256 does not match CP018")
    glyphs = {int(entry["encoded_code"], 16) for entry in font["mapping"]}
    files = {entry["path"]: entry for entry in inner["files"]}
    rows = {entry["resource"]: [] for entry in reports}
    for line in source_rows.splitlines():
        row = json.loads(line)
        records = rows[row["resource"]]
        require(row["index"] == len(records), "Missing or out-of-order source menu index")
        records.append(row)

    baseline = {}
    for report in reports:
        resource = report["resource"]
        file = files[resource]
        require(len(rows[resource]) == report["records"], f"{resource}: invalid record count")
        records = []
        offset = 6 + 2 * len(rows[resource])
        for row in rows[resource]:
            raw = bytes.fromhex(row["raw_hex"])
            padding = bytes.fromhex(row["padding_hex"])
            span = len(raw) + len(padding)
            require(row["offset"] == offset and row["span_bytes"] == span,
                    f"{resource}: source record range mismatch")
            require(raw.decode("cp932") == row["source"], f"{resource}: source text mismatch")
            records.append((raw, padding))
            offset += span
        rebuilt = build_menu(records, file["size"], {})
        require(sha256(rebuilt) == report["sha256"] == file["sha256"],
                f"{resource}: no-op SHA-256 mismatch")
        baseline[resource] = (file, records, rebuilt)
    return rows, baseline, glyphs


def load_canonical(manifest, source_rows):
    entry = next(entry for entry in manifest["canonical"] if entry["path"] == MENU)
    payload = (PROJECT / MENU).read_bytes()
    require(git_blob(payload) == entry["git_blob_sha"], "Canonical menu blob does not match CP018")
    drafts = {}
    for line in payload.splitlines():
        row = json.loads(line)
        key = row["resource"], row["index"]
        require(key not in drafts, f"{key}: duplicate canonical menu key")
        drafts[key] = row
    expected = {
        (resource, row["index"])
        for resource, rows in source_rows.items() if resource != CREDITS for row in rows
    }
    require(drafts.keys() == expected and len(drafts) == entry["count"],
            "Canonical menu keys do not match the non-credit source records")
    return drafts


def prepare_text(draft, source, glyphs):
    text = draft["translation_vi"]
    if draft["status"] == "keep_original":
        require(text == source["source"], "keep_original differs from source")
        return "keep_original", None
    require(draft["status"] in {"translated_draft", "draft_needs_context"}, "Unknown draft status")
    require(text.strip() and unicodedata.is_normalized("NFC", text), "Empty or non-NFC draft")
    require(all(char in "\r\n\t\u3000" or char.isprintable() for char in text),
            "Unsupported control character")
    require(CONTROL.findall(text) == CONTROL.findall(source["source"]),
            "Ordered control tokens differ")
    try:
        encoded = text.encode("cp932")
    except UnicodeEncodeError:
        return "needs_cp932_remap", None
    if encoded.decode("cp932") != text:
        return "needs_cp932_remap", None
    if any(int.from_bytes(char.encode("cp932"), "big") not in glyphs
           for char in text if char not in "\r\n\t"):
        return "missing_dfn_mapping", None
    return "encodable_with_stock_mapping", encoded


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="Unmodified CP018 source ZIP")
    parser.add_argument("--menu", choices=("menutxt", "soltxt", "systxt", "tutotxt"))
    parser.add_argument("--index", type=int, action="append", default=[])
    parser.add_argument("--rom", type=Path, help="Optionally embed the selected menu in clean YBSJ rev0")
    parser.add_argument("--out", type=Path, help="New DAT path, or new ROM path with --rom")
    args = parser.parse_args()
    if not (bool(args.menu) == bool(args.index) == bool(args.out)) or (args.rom and not args.out):
        parser.error("Use --menu, --index and --out together; --rom is optional with all three")
    try:
        manifest = json.loads((PROJECT / "handoff/MANIFEST.json").read_text(encoding="utf-8"))
        rows, baseline, glyphs = load_baseline(args.archive, manifest)
        canonical = load_canonical(manifest, rows)
        prepared = {
            (resource, index): prepare_text(draft, rows[resource][index], glyphs)
            for (resource, index), draft in canonical.items()
        }
        print(json.dumps({
            "no_op_menu_sha256": {resource: sha256(menu) for resource, (_, _, menu) in baseline.items()},
            "no_op_records": sum(len(records) for _, records, _ in baseline.values()),
            "canonical_menu_records": len(canonical),
            "preflight": dict(Counter(status for status, _ in prepared.values())),
        }, indent=2))
        if args.menu:
            resource = f"data/menu/{args.menu}.dat"
            file, records, clean = baseline[resource]
            replacements = {}
            for index in args.index:
                status, encoded = prepared.get((resource, index), ("unknown_index", None))
                require(encoded is not None, f"{resource} index {index}: {status}")
                replacements[index] = encoded
            output = build_menu(records, len(clean), replacements)
            if args.rom:
                rom = args.rom.read_bytes()
                source = manifest["source"]
                require(len(rom) == source["rom_size"] and sha256(rom) == source["rom_sha256"],
                        "ROM does not match the exact YBSJ rev0 baseline")
                start = file["rom_offset"]
                end = start + len(clean)
                require(rom[start:end] == clean, "Embedded menu differs from the verified baseline")
                output = rom[:start] + output + rom[end:]
            with TemporaryDirectory(dir=args.out.parent) as temporary:
                staged = Path(temporary) / "output"
                staged.write_bytes(output)
                os.link(staged, args.out)
            print(f"{args.out}: {len(output)} bytes; SHA-256 {sha256(output)}")
    except (ValueError, OSError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
