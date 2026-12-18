"""Offline extraction of WA151 01.00.0700 E3 plaintext files.

Use extract(src, out) with the five *_0700.bin files in src and a new out path.
Offsets and SHA-256 values are fixed to this release. No other assets are needed.
All paths and output hashes are validated before creating the output tree.
"""

from __future__ import annotations

import gzip
import re
import stat
import struct
from hashlib import sha256
from pathlib import Path, PureWindowsPath


# The offsets are relative to the start of each plaintext stream.
INPUTS = {
    "bootloader_0700.bin": (237472, "71263bcffd691a8515bd80d753220571fa3f2f5204f5e7ebbe5b1204461f7c8b"),
    "m7firmware_0700.bin": (1957344, "15ac26ca0a0906314f65e05f44bf2a36db3ad713467576013582cd1f20cf728f"),
    "normal_0700.bin": (21544992, "3c7e93f2d9d5d650e2396609334780778cd56e2d8b45775881c96a1ae3713926"),
    "tos_0700.bin": (539296, "ab0ecd54b1bec2e47665fcf837e36edc87bfb2aac410491ed151efe338db318c"),
    "scp_0700.bin": (119008, "9786fc7579bf5be8c2a18f64c3d548f48bfda9fb99d9fa0bba1c6fd1afec73ab"),
}

LAYOUT = {
    "bootloader_0700": {
        "BLLK.bin": (0, 237328),
        "BLFA.bin": (237344, 128),
    },
    "m7firmware_0700": {
        "M7FW.bin": (0, 1564068),
        "REC1.bin": (1564096, 393232),
    },
    "normal_0700": {
        "kernel.Image": (0, 18024456),  # Contiguous KERN and KN01 through KN17
        "LRFS": (18024480, 2815744),
        "LDTB.dtb": (20840224, 234850),
        "DTB2.dtb": (21075104, 234850),
        "DTB3.dtb": (21309984, 235001),
    },
    "tos_0700": {
        "LATF.bin": (0, 37184),
        "TZOS.bin": (37184, 502112),
    },
    "scp_0700": {
        "BLM0.bin": (0, 118988),
    },
}

OUTPUT_SHA256 = {
    "bootloader_0700/BLFA.bin": "263b3b9625d5972e6d0bad02298f06393f69f4ba2ce85b352ea702e2b04e73e8",
    "bootloader_0700/BLLK.bin": "ba51def6d88c752ad86ab2845e6e1e3b9a15109da119e2924027cd66a7b664c1",
    "m7firmware_0700/M7FW.bin": "c0db4d8d5c633bd715d369312d2a5d19dd2957fa37383bff14526b558c7457cc",
    "m7firmware_0700/REC1.bin": "5e64a897ea96796695015883d5ab77ce1bc8876b51cd4c9be7c8ec4ff9db15cd",
    "m7firmware_0700/REC1.records.tsv": "a06dab8fc167566d678e48f0311ddb6a629dfd618a558d668ad35be28f41f982",
    "m7firmware_0700/REC1.trailing.bin": "928e377a276abd26d3ffe65ee53fc34394cf909ad948d6d0be68ecf3df63a349",
    "normal_0700/DTB2.dtb": "3534fcb0cd8b09cd4b3601d099be9253b52798fb0c56a9918d17af42b6a97f44",
    "normal_0700/DTB2.dts": "9e95b9d3b3b01bb923ed93d58beffdf76a41b6d38101f5c8d64087089f26c282",
    "normal_0700/DTB3.dtb": "b348d1af06320816b4c26680d4b61ed20e02c8e558cbcc15012df807abf4c9a4",
    "normal_0700/DTB3.dts": "21ccbe968d22bccf52236f101d48796dfbebb885a8d8415e36f1a7f61766b730",
    "normal_0700/initramfs/bin.symlink.txt": "5a846af391ce716f19f139f6a930063ccec52406e5600593cc832993f0ae494a",
    "normal_0700/initramfs/bugreports.symlink.txt": "760916c0eec6d69944858fa4f98f324d2e5fb35cce140ae6e54873dabff9dfbf",
    "normal_0700/initramfs/d.symlink.txt": "5a5c30126e2ec8786a92019cbb9502bb5ae622944e61043e947d44b46a19697a",
    "normal_0700/initramfs/default.prop.symlink.txt": "958fad083e08fc0c22b1ecf549f95105122504f7df989f789575995d53cf8094",
    "normal_0700/initramfs/etc.symlink.txt": "fa7072dfb48cf30b766df0ad439ba27d362f4abe061d99c65fb52f0800f14190",
    "normal_0700/initramfs/file_fstab_a": "456b74cca17809860eaf2f638d2b3b1547b73c66770121bf5e1e0855ddf3a075",
    "normal_0700/initramfs/file_fstab_b": "66f9ff6690119009590cb6529892aec4eec2adb6851ff45e0330641e57ad764f",
    "normal_0700/initramfs/init": "a60d1ffb2b0bcb94bf4de83ed8669345fb0981890e8afa4f23ef58578cf83ceb",
    "normal_0700/initramfs/init.devtmpfs.rc": "d8ca237939bb1e556503d9011ecddc3a533a985ec738853eb497a11b6364ae62",
    "normal_0700/initramfs/init.environ.plt.rc": "df3e3126f7ce355f25f005f132242ac74cd68d2ffac424e94765434de473ffaa",
    "normal_0700/initramfs/init.environ.rc": "3ea9d09508e10ae4b0172302d4ad4554c786cc6ee7351f4c06fa2db73a80c7c7",
    "normal_0700/initramfs/init.rc": "d91fa0dd91c1a37d9575124e85e025f28020b273d883ad808234656b0b05f693",
    "normal_0700/initramfs/init.ueventd.rc": "b49c21f69dde9e3e17157b71277ef518594b068390d8b08fe1125357570f7d3d",
    "normal_0700/initramfs/odm/app.symlink.txt": "6baf243aaa7f64a9d4579335978eac8e4a0ef7092b9ecc124931805ee488584c",
    "normal_0700/initramfs/odm/bin.symlink.txt": "ff48448a8a94508866b1863b25169d2de73d802b9636973cebc80807ee8ef826",
    "normal_0700/initramfs/odm/etc.symlink.txt": "33c86902a880dbe1b25a9f7471c45237b581485a082477f3c5f981ae2cc71f4d",
    "normal_0700/initramfs/odm/firmware.symlink.txt": "25802d5eebbceb9864672d96aa88d0b5ea1837bec522de31f737772026a14518",
    "normal_0700/initramfs/odm/framework.symlink.txt": "010b5a62527a0442a59f113e5c6c76b44a500971acc337c9488505006982c413",
    "normal_0700/initramfs/odm/lib.symlink.txt": "f3f2c93f9f848c65758789aceaa3332906738e3c4772570333c18c49ebf26721",
    "normal_0700/initramfs/odm/lib64.symlink.txt": "03d9fef5f2366ae48504de91c07c15d60b0a954b4d0e022a1feacdfbb94b107b",
    "normal_0700/initramfs/odm/overlay.symlink.txt": "67f67e690ce38cafe7e7877e4e91c60991fb80fe8a2aeb92986b8f857378452a",
    "normal_0700/initramfs/odm/priv-app.symlink.txt": "b643fcc5122e1374fc35adf921513bc43c1f74a4dcfd1010d201c1f89d5d5447",
    "normal_0700/initramfs/product.symlink.txt": "c0b274b992ff0d8fb4983152fdc5c9ea78a304d8657620d4a6a50462d5a60bef",
    "normal_0700/initramfs/res/keys": "5c07294fc1cf20dbee31a4424426c0940ac52454645b9226c4d9ca55f18ca1fb",
    "normal_0700/initramfs/sbin/init_part": "c7949e667735d1e022f459ff99f80c1e978d35fbbc409df2d47f70d4cdc7fbb5",
    "normal_0700/initramfs/sbin/ueventd.symlink.txt": "2d2c3fd77b6302709fdcb1c427721f83e26e25d13672caa216d6b377e529d9b0",
    "normal_0700/initramfs/sbin/watchdogd.symlink.txt": "2d2c3fd77b6302709fdcb1c427721f83e26e25d13672caa216d6b377e529d9b0",
    "normal_0700/initramfs/sdcard.symlink.txt": "3c52a31296303ea9cca68e43d888a3dcf0e5ad7276c183ef68fae7f30815045c",
    "normal_0700/initramfs/SYMLINKS.tsv": "3536d153f2719fcb96d66ef27b4a167a8597e915a77feff62eb651457b681a72",
    "normal_0700/initramfs/ueventd.rc": "93083e76877db3f4a9a29eedfc77cbd7cde68ae8f325c70cbb99540ab84c4389",
    "normal_0700/initramfs/verity_key": "e96ba1446d586361d7252b70c8af2936186614a7805e2f305dd06e58b89037ab",
    "normal_0700/kernel.ikconfig": "f9dac27c19407af0c5eb17c76f2612ceb3ec454153f44f7f90da9f52183d72c5",
    "normal_0700/kernel.Image": "144ed226d36bf306a7fa639327cce138733d413f5a80f27be2255d43f996f284",
    "normal_0700/LDTB.dtb": "3534fcb0cd8b09cd4b3601d099be9253b52798fb0c56a9918d17af42b6a97f44",
    "normal_0700/LDTB.dts": "9e95b9d3b3b01bb923ed93d58beffdf76a41b6d38101f5c8d64087089f26c282",
    "normal_0700/vdso.so": "dc99b211a0d5cbd0119d4f53da09cd1afe4ae85545d62511e4831466c3518e85",
    "scp_0700/BLM0.bin": "12b53bd75055c601a042b3cdcbbc2806d111ca17ce2b06090be581d7e5795ee4",
    "tos_0700/LATF.bin": "36ff7583c54a05e4f5fa143f578822f2cdf063214308637f8de86cd1b4849e45",
    "tos_0700/TZOS.bin": "fcae3c66bc8d155a027f898425d3e966edee8609978d8d580294520b129b1647",
}


def _lines(lines: list[str]) -> bytes:
    """Reproduce the reference text exports on all host platforms."""
    return ("\r\n".join(lines) + "\r\n").encode("utf-8")


def _validate_path(name: str) -> None:
    """Accept only simple portable components, including on Windows."""
    for part in name.split("/"):
        if (not re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_.-]*", part)
                or part.endswith(".") or PureWindowsPath(part).is_reserved()):
            raise ValueError(f"Unsafe archive name: {name!r}")


def _initramfs(data: bytes) -> tuple[dict[str, bytes], set[str]]:
    """Read this release's newc archive. Represent links as inert text files."""
    pos = 0
    files = {}
    directories = set()
    links = ["name\ttarget"]
    seen = set()
    while True:
        header = data[pos:pos + 110]
        if not re.fullmatch(rb"070701[0-9A-Fa-f]{104}", header):
            raise ValueError(f"Invalid newc header at offset {pos}")
        fields = [int(header[i:i + 8], 16) for i in range(6, 110, 8)]
        mode, size, namesize = fields[1], fields[6], fields[11]
        start = pos + 110
        end = start + namesize
        if namesize < 2 or end > len(data) or data[end - 1] != 0:
            raise ValueError("Invalid newc name")
        name = data[start:end - 1].decode("ascii")
        start = (end + 3) & ~3
        end = start + size
        pos = (end + 3) & ~3
        if pos > len(data):
            raise ValueError("Truncated newc member")
        if name == "TRAILER!!!":
            if size or any(data[pos:]):
                raise ValueError("Unexpected data at end of initramfs")
            break
        _validate_path(name)
        payload = data[start:end]
        if stat.S_ISLNK(mode):
            target = payload.decode("ascii")
            if not target.isprintable():
                raise ValueError(f"Invalid link text for {name}")
            links.append(f"{name}\t{target}")
            name += ".symlink.txt"
        elif stat.S_ISDIR(mode):
            if size:
                raise ValueError(f"Directory has data: {name}")
            directories.add(name)
        elif not stat.S_ISREG(mode) or fields[4] != 1:
            raise ValueError(f"Unsupported newc member: {name}")
        key = name.casefold()
        if key in seen or key == "symlinks.tsv":
            raise ValueError(f"Duplicate newc member: {name}")
        seen.add(key)
        if not stat.S_ISDIR(mode):
            files[name] = payload
    files["SYMLINKS.tsv"] = _lines(links)
    return files, directories


def _property(raw: bytes) -> str:
    """Use the same text, cell and byte conventions as the reference DTS view."""
    if not raw:
        return '""'
    if raw.endswith(b"\0") and all(c == 0 or 32 <= c < 127 for c in raw):
        parts = raw[:-1].decode("ascii").split("\0")
        if all(parts):
            return ", ".join('"' + s.replace('"', '\\"') + '"' for s in parts)
    if len(raw) % 4 == 0:
        return " ".join(f"<{v:08x}>" for v, in struct.iter_unpack(">I", raw))
    return "[" + raw.hex(" ") + "]"


def _dts(data: bytes) -> bytes:
    """Create a human-readable rendering of a flattened device tree."""
    magic, total, pos, strings, _, version, _, cpu, nstrings, nstruct = (
        struct.unpack_from(">10I", data)
    )
    limit = pos + nstruct
    if magic != 0xD00DFEED or total != len(data) or max(limit, strings + nstrings) > total:
        raise ValueError("Invalid device tree header")
    lines = ["/dts-v1/;", "", f"// totalsize={total} version={version} "
             f"strtab={nstrings} struct={nstruct} boot_cpuid={cpu}"]
    depth = 0
    while pos + 4 <= limit:
        token, = struct.unpack_from(">I", data, pos)
        pos += 4
        if token == 1:  # FDT_BEGIN_NODE
            end = data.index(0, pos, limit)
            name = data[pos:end].decode("latin1") or "/"
            lines.append("    " * depth + name + " {")
            depth += 1
            pos = (end + 4) & ~3
        elif token == 2 and depth:  # FDT_END_NODE
            depth -= 1
            lines.append("    " * depth + "};")
        elif token == 3:  # FDT_PROP
            length, offset = struct.unpack_from(">II", data, pos)
            pos += 8
            end = data.index(0, strings + offset, strings + nstrings)
            name = data[strings + offset:end].decode("latin1")
            value = _property(data[pos:pos + length])
            lines.append("    " * depth + f"{name} = {value};")
            pos = (pos + length + 3) & ~3
        elif token == 4:  # FDT_NOP
            continue
        elif token == 9 and depth == 0:  # FDT_END
            return _lines(lines)
        else:
            raise ValueError(f"Unexpected device tree token {token}")
    raise ValueError("Missing device tree end token")


def _rec1(data: bytes) -> dict[str, bytes]:
    """Match the older descriptive TSV, including its two speculative tail rows.

    The final two candidate rows overlap field names. Retain REC1.bin as the
    authoritative source. The TSV and trailing split are for compatibility.
    """
    rows = ["idx\tname\thash32\tidx16\tu0\tu1"]
    for index in range(150):
        offset = 76 * index
        name = data[offset:offset + 64].split(b"\0", 1)[0].decode("ascii")
        word, part, u0, u1 = struct.unpack_from("<IHHH", data, offset + 64)
        rows.append(f"{index}\t{name}\t{word:#010x}\t{part:#06x}\t{u0}\t{u1}")
    return {"REC1.records.tsv": _lines(rows), "REC1.trailing.bin": data[76 * 150:]}


def _normal(parts: dict[str, bytes]) -> set[str]:
    kernel = parts["kernel.Image"]
    start = kernel.index(b"IKCFG_ST") + 8
    end = kernel.index(b"IKCFG_ED", start)
    parts["kernel.ikconfig"] = gzip.decompress(kernel[start:end])
    # The reference vDSO export covers the ELF load segment in this kernel.
    parts["vdso.so"] = kernel[11558912:11558912 + 1824]
    for tree in ("LDTB", "DTB2", "DTB3"):
        parts[tree + ".dts"] = _dts(parts[tree + ".dtb"])
    files, folders = _initramfs(parts.pop("LRFS"))
    parts.update({"initramfs/" + name: data for name, data in files.items()})
    return {"initramfs/" + name for name in folders}


def extract(src: Path, out: Path) -> None:
    """Expand five verified plaintext files into a new reference-compatible tree.

    Raise FileExistsError for an existing output and ValueError for mismatched
    content. No file from the archive is executed or installed.
    """
    src, out = Path(src), Path(out)
    if out.exists() or out.is_symlink():
        raise FileExistsError(out)

    files = {}
    directories = set()
    for filename, (size, digest) in INPUTS.items():
        path = src / filename
        if path.is_symlink() or not path.is_file() or path.stat().st_size != size:
            raise ValueError(f"Expected a regular {size}-byte file: {path}")
        data = path.read_bytes()
        if sha256(data).hexdigest() != digest:
            raise ValueError(f"Input SHA-256 mismatch: {path}")
        base = path.stem
        parts = {
            name: data[start:start + length]
            for name, (start, length) in LAYOUT[base].items()
        }
        if base == "normal_0700":
            directories.update(base + "/" + name for name in _normal(parts))
        elif base == "m7firmware_0700":
            parts.update(_rec1(parts["REC1.bin"]))
        files.update({base + "/" + name: value for name, value in parts.items()})

    if files.keys() != OUTPUT_SHA256.keys():
        raise ValueError("Unexpected output file set")
    for name, value in files.items():
        _validate_path(name)
        if sha256(value).hexdigest() != OUTPUT_SHA256[name]:
            raise ValueError(f"Output SHA-256 mismatch: {name}")
        directories.update(parent.as_posix() for parent in Path(name).parents if parent.parts)
    for name in directories:
        _validate_path(name)

    # Create each path once and never overwrite existing entries. Link targets
    # remain text even when the host allows symlink creation.
    out.mkdir(parents=True)
    root = out.resolve(strict=True)
    for name in sorted(directories, key=lambda s: (s.count("/"), s)):
        dest = root / name
        if dest.parent.resolve(strict=True) != dest.parent:
            raise ValueError(f"Unexpected directory redirection: {name}")
        dest.mkdir()
    for name, value in files.items():
        dest = root / name
        if dest.parent.resolve(strict=True) != dest.parent:
            raise ValueError(f"Unexpected file redirection: {name}")
        with dest.open("xb") as stream:
            stream.write(value)
