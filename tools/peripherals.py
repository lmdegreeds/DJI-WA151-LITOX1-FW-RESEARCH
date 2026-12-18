"""Inventory ten WA151 0700 plaintext modules and unpack the UC6580 image.

Usage: python -I -B tools/peripherals.py MODULE_DIRECTORY NEW_OUTPUT_DIRECTORY
Only the standard library is needed. No executable content is run.
"""

import argparse
import hashlib
import json
from pathlib import Path
import struct
import zlib


# Reference hashes of the plaintext files, without container padding.
MODULES = {
    "B38K": "dfdabb464b427d375ade2850fd9c7a2fc21a0d6c665e40fa6c9984808cb497c7",
    "B38P": "781b948164860202b922d33766ab2a5ebb31f604cac9e2957b88a1c6c196c0d3",
    "B39K": "2dff6ce676d4af44fac7a18a7a5731aaf59ddefebdbef7b657d228a67c15502d",
    "B39P": "6e1630b2fd9c6860e77353bf5e190826d975930c104dc8f8e94718e184dc0bfa",
    "BTPK": "7db5c88a853dd0bad8478b355c3f0da79f120c7ea2168b4c102f9ffcce1ba333",
    "BTPP": "090cbd6a8b56f0f0b8d2e2485dec2c4e09fbbf32cc0bbf73c0668482b8abe213",
    "bk1661": "16c3e0321bb97e9163acd9974f7f48b4ac3a0668900f0081d745d90eba2a0624",
    "mc01": "c6bd3a04cc90df48c3ae722ee3e9522aa10a755e9fa61e50e32ffb5c702fbcdd",
    "mc02": "8551f18189cfef3cb693b490bfcac57a0aec5b0220dbde667a40162a4a62a4ac",
    "uc6580": "df6c15679340bc0debaf251d296a5487cbd50e59484040d371fd13a7da6e227f",
}
APP_HASH = "7707caeb48423d51421fdd0a7fa8cdec8ccc11ec344d0e50c83e80cad3205352"
TYPES = {
    "mc01": "ESC firmware (mc01)",
    "mc02": "ESC firmware (mc02)",
    "bk1661": "BK1661 GNSS image",
    "uc6580": "UC6580 GNSS image",
}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def describe(data):
    return {"size": len(data), "sha256": hashlib.sha256(data).hexdigest()}


def lzo1x(src, size):
    """Decode one bounded LZO1X block with a fresh dictionary."""
    require(0 < size <= 65536 and 0 < len(src) < size, "Invalid block sizes")
    pos = 0
    result = bytearray()

    def take(n):
        nonlocal pos
        require(pos + n <= len(src), "Truncated LZO1X input")
        pos += n
        return src[pos - n:pos]

    def length(value, mask):
        if value & mask:
            return value & mask
        count = mask
        while not (part := take(1)[0]):
            count += 255
        return count + part

    def literals(n):
        require(len(result) + n <= size, "LZO1X literal overflow")
        result.extend(take(n))
        return n

    # The previous literal count determines the meaning of opcodes 0..15.
    previous = literals(take(1)[0] - 17) if src[0] > 17 else 0
    while True:
        op = take(1)[0]
        tail = op & 3
        if op < 16:
            if not previous:
                previous = literals(length(op, 15) + 3)
                continue
            distance = 1 + (op >> 2) + (take(1)[0] << 2)
            count = 2
            if previous >= 4:
                distance += 2048
                count = 3
        elif op >= 64:
            distance = 1 + ((op >> 2) & 7) + (take(1)[0] << 3)
            count = (op >> 5) + 1
        else:
            count = length(op, 31 if op >= 32 else 7) + 2
            word = int.from_bytes(take(2), "little")
            tail = word & 3
            distance = word >> 2
            if op >= 32:
                distance += 1
            else:
                distance += (op & 8) << 11
                if not distance:
                    require(op == 17 and word == 0 and pos == len(src)
                            and len(result) == size, "Invalid LZO1X terminator")
                    return bytes(result)
                distance += 16384
        require(0 < distance <= len(result) and len(result) + count <= size,
                "Invalid LZO1X match")
        for _ in range(count):
            result.append(result[-distance])
        previous = literals(tail)


def application(data):
    """Read the observed UC6580 lzop variant with 4-byte block alignment."""
    require(len(data) >= 38 and data.startswith(b"\x89LZO\0\r\n\x1a\n")
            and data[15:21] == bytes.fromhex("03090e300031"), "Unknown UC6580 LZO header")
    pos = 34 + data[33]
    require(pos + 4 <= len(data) and zlib.adler32(data[9:pos]) ==
            struct.unpack_from(">I", data, pos)[0], "Bad LZO header checksum")
    pos += 4
    blocks = []
    app = bytearray()
    while True:
        require(pos + 4 <= len(data), "Missing LZO terminator")
        size = struct.unpack_from(">I", data, pos)[0]
        if size == 0:
            pos += 4
            break
        require(pos + 12 <= len(data) and len(blocks) < 7, "Invalid LZO block header")
        packed, checksum = struct.unpack_from(">II", data, pos + 4)
        end = pos + 12 + packed
        aligned = (end + 3) & ~3
        require(aligned <= len(data) and not any(data[end:aligned]), "Bad LZO bounds or padding")
        plain = lzo1x(data[pos + 12:end], size)
        require(zlib.adler32(plain) == checksum, "Bad LZO block checksum")
        blocks.append({"header_offset_in_segment": pos, "compressed_size": packed,
                       "output_offset": len(app), "adler32": f"{checksum:08x}", **describe(plain)})
        app.extend(plain)
        pos = aligned
    require(len(data) - pos == 16 and len(blocks) == 7
            and hashlib.sha256(app).hexdigest() == APP_HASH, "Unexpected UC6580 application")
    return bytes(app), {"blocks": blocks, "stream_size": pos, "trailer_size": len(data) - pos}


def unpack_uc6580(data):
    require(data[:4] == b"0856" and len(data) >= 34
            and struct.unpack_from("<I", data, 4)[0] == len(data) - 34, "Bad UC6580 wrapper")
    layout = [(0xA0A1A2A3, "seg1_boot.bin"), (0xA0A1A2A3, "seg2_boot2.bin"),
              (0xA3A4A5A6, "seg3_app.bin"), (0xA4A5A6A7, "seg4_data.bin")]
    pos = 34
    segments = []
    files = {}
    for magic, name in layout:
        require(pos + 32 <= len(data), "Truncated segment header")
        tag, size = struct.unpack_from("<I8xI", data, pos)
        end = pos + 32 + size
        require(tag == magic and size > 0 and end <= len(data), "Bad segment type or size")
        files[name] = data[pos + 32:end]
        segments.append({"file": "uc6580/" + name, "header_offset": pos,
                         "payload_offset": pos + 32, **describe(files[name])})
        pos = end
    require(pos == len(data), "Unparsed bytes after segment four")
    app, details = application(files["seg3_app.bin"])
    files["application.bin"] = app
    return files, {"segments": segments, "application": {
        "file": "uc6580/application.bin", **describe(app), **details}}


def extract(src: Path, out: Path):
    """Validate all ten inputs before creating a new output tree."""
    src, out = Path(src), Path(out)
    if out.exists():
        raise FileExistsError(f"Output already exists: {out}")
    paths = {p.name: p for p in src.iterdir() if p.suffix.lower() == ".out"}
    expected = {name + ".out" for name in MODULES}
    require(paths.keys() == expected, f"Unexpected or missing inputs: {sorted(paths.keys() ^ expected)}")
    modules = {}
    for name, digest in MODULES.items():
        path = paths[name + ".out"]
        require(path.is_file() and not path.is_symlink() and path.stat().st_size <= 2097184,
                f"Invalid input: {path.name}")
        data = path.read_bytes()
        info = describe(data)
        require(info["sha256"] == digest, f"SHA-256 mismatch: {path.name}")
        info["type"] = TYPES.get(name, "WA151_v1_bat battery firmware")
        if name == "uc6580":
            files, details = unpack_uc6580(data)
            info.update(details)
        modules[path.name] = info
    manifest = {"release": "01.00.0700", "modules": modules}
    out.mkdir(parents=True, exist_ok=False)
    (out / "uc6580").mkdir()
    for name, contents in files.items():
        (out / "uc6580" / name).write_bytes(contents)
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return manifest


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("src", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    extract(args.src, args.out)
    print(f"Verified 10 modules and unpacked 4 UC6580 segments and 7 LZO blocks in {args.out}")
