"""Verify the WA151 0700 plaintext set and unpack it offline. Python 3.11+."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import struct
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
BASE = ROOT / "firmware/0700"
KINDS = ("e3", "radio", "peripherals", "ta", "ml")


def require(ok, label):
    if not ok:
        raise ValueError(f"Unexpected data in {label}")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def verify():
    index = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    seen = set()
    for item in index["files"]:
        path = (ROOT / item["path"]).resolve()
        require(path.is_relative_to(BASE) and path not in seen, path)
        seen.add(path)
        require(path.stat().st_size == item["bytes"], path)
        with path.open("rb") as stream:
            require(hashlib.file_digest(stream, "sha256").hexdigest() == item["sha256"], path)
    require(index["release"] == "01.00.0700" and len(seen) == index["count"], "manifest")
    print(f"Verified {len(seen)} source files by SHA-256")


def save_report(out, rows):
    (out / "manifest.json").write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")


def radio(src, out):
    """Use verified lengths, omit per-chunk padding and check each result."""
    images = json.loads((src / "verify.json").read_text(encoding="utf-8"))["images"]
    require(set(images) == {"ap", "cp", "dsp", "l1c", "scp"}, "Sparrow2 streams")
    out.mkdir(parents=True, exist_ok=False)
    rows = {}
    for name, info in images.items():
        data = (src / (name + ".bin")).read_bytes()
        require(digest(data) == info["stream_sha256"], name)
        for part in info["chunks"]:
            ident, pos, size = part["id"], part["offset"], part["size"]
            require(ident in {"BLLK", "CP2", "BLM0", "L1C2"} and 0 <= pos < pos + size <= len(data), name)
            raw = data[pos:pos + size]
            filename = f"{name}_{ident}.bin"
            require(digest(raw) == part["sha256"] and filename not in rows, filename)
            (out / filename).write_bytes(raw)
            rows[filename] = {"offset": pos, "bytes": size, "sha256": digest(raw)}
    require(len(rows) == 7, "Sparrow2 chunks")
    save_report(out, rows)


def ml(src, out):
    """Split the length-delimited graph from all remaining bytes, without re-encoding."""
    out.mkdir(parents=True, exist_ok=False)
    rows = {}
    for path in sorted(src.glob("*.json.eng")):
        data = path.read_bytes()
        magic, size = struct.unpack_from("<IQ", data)
        end = 12 + size
        require(magic == 0x12345600 and 12 < end < len(data), path)
        graph, tail = data[12:end], data[end:]
        nodes = json.loads(graph)["nodes"]
        require(isinstance(nodes, list), path)
        folder = out / path.name
        folder.mkdir()
        (folder / "header.bin").write_bytes(data[:12])
        (folder / "graph.json").write_bytes(graph)
        (folder / "tail.bin").write_bytes(tail)
        rows[path.name] = {"graph_bytes": size, "nodes": len(nodes), "tail_offset": end,
                           "tail_bytes": len(tail), "tail_sha256": digest(tail)}
    require(len(rows) == 20, "model count")
    save_report(out, rows)


def ta(src, out):
    """Export on-disk PT_LOAD segments of the plaintext ADS-B AArch64 ELF."""
    out.mkdir(parents=True, exist_ok=False)
    data = (src / "ad09a153_0600_plain.elf").read_bytes()
    require(data[:6] == b"\x7fELF\x02\x01" and struct.unpack_from("<H", data, 18)[0] == 183, "ELF64")
    start, = struct.unpack_from("<Q", data, 32)
    step, count = struct.unpack_from("<HH", data, 54)
    require(step == 56 and start + count * step <= len(data), "ELF program headers")
    rows = {}
    for index in range(count):
        kind, flags, offset, addr, _, size, mem, align = struct.unpack_from("<IIQQQQQQ", data, start + index * step)
        if kind != 1:
            continue
        require(offset + size <= len(data) and size <= mem, "PT_LOAD")
        raw = data[offset:offset + size]
        filename = f"LOAD_{index:02}.bin"
        (out / filename).write_bytes(raw)
        rows[filename] = {"offset": offset, "address": hex(addr), "bytes": size, "memory_bytes": mem,
                          "flags": flags, "alignment": align, "sha256": digest(raw)}
    require(rows, "PT_LOAD count")
    save_report(out, rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task", choices=("verify", "all", *KINDS))
    parser.add_argument("--out", type=Path, default=ROOT / "work")
    args = parser.parse_args()
    verify()
    if args.task == "verify":
        return
    import e3
    import peripherals
    handlers = {
        "e3": (e3.extract, "nested"), "radio": (radio, "radio"),
        "peripherals": (peripherals.extract, "modules"), "ta": (ta, "ta"), "ml": (ml, "ml")
    }
    selected = KINDS if args.task == "all" else (args.task,)
    for name in selected:
        target = args.out / name
        if target.exists() or target.is_symlink():
            parser.error(f"{target} already exists. Choose a new --out directory.")
    for name in selected:
        handler, source = handlers[name]
        dest = args.out / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        handler(BASE / source, dest)
        print(f"{name} -> {dest}")


if __name__ == "__main__":
    main()
