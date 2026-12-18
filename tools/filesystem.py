"""Extract only the open WA151 0700 OTA data. No mounting or execution of the payload."""
import argparse
from hashlib import file_digest, sha256
from pathlib import Path, PureWindowsPath
import shutil
import subprocess
import json
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / "firmware/0700/ota"
ARCHIVE = FOLDER / "0700-open.zip"
EXPECTED = "99a57faaadc140dd48fb529dba68de9a7ad2831d0a72b34b007fb62703b7d3e8"
RESULT = {
    "system": (603979776, "f3d853a29c6970b748ab7c425835db6bad84c091239df73a58d4fadb42ea7b13"),
    "squashfs": (80527360, "5cb38bc7cd48eb5b9ec3e5859f3b2b2fe8dfdd6824e1166856882b352d88cff5"),
}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def digest(path):
    with path.open("rb") as stream:
        return file_digest(stream, "sha256").hexdigest()


def read(src, name):
    raw = src.read(name)
    entry = INDEX[name]
    check(sha256(raw).hexdigest() == entry["sha256"] and len(raw) == entry["bytes"], name)
    return raw


def files(src, kind, out):
    names = {
        "metadata": lambda p: p.startswith("META-INF/") or p == "compatibility.zip",
        "vendor": lambda p: p.startswith("vendor/"),
        "sdrh": lambda p: p.startswith("vendor/modem_firmware/sparrow2/"),
        "blocks": lambda p: p.startswith("system."),
    }
    selected = [k for k in INDEX if names[kind](k)]
    check(len(selected) == {"metadata": 5, "vendor": 59, "sdrh": 6, "blocks": 3}[kind], kind)
    out.mkdir(parents=True, exist_ok=False)
    for name in selected:
        path = PureWindowsPath(name)
        check(not path.anchor and ".." not in path.parts and ":" not in name, name)
        dest = out / (name.removeprefix("vendor/") if kind == "vendor" else name)
        if kind == "sdrh":
            dest = out / path.name
        dest.parent.mkdir(parents=True, exist_ok=True)
        data = read(src, name)
        if name.startswith("vendor/modem_firmware/sparrow2/"):
            check(data[:4] == b"SDRH" and int.from_bytes(data[12:16], "little") == len(data), name)
        with dest.open("xb") as f:
            f.write(data)
    print(f"{kind} -> {out} ({len(selected)} files)")


def ext4(src, part, stream, length):
    import brotli
    lines = read(src, part + ".transfer.list").decode("ascii").splitlines()
    check(lines[0] == "4" and lines[2:4] == ["0", "0"], "Expected a full v4 transfer")
    data = memoryview(brotli.decompress(read(src, part + ".new.dat.br")))
    stream.truncate(length)
    pos = 0
    for line in lines[4:]:
        command, spec = line.split()
        count, *ranges = map(int, spec.split(","))
        check(command in ("new", "erase", "zero") and count == len(ranges) and count % 2 == 0, line)
        # A newly created sparse image already contains zeroes in unwritten ranges.
        if command == "new":
            for start, stop in zip(ranges[::2], ranges[1::2]):
                end = pos + (stop - start) * 4096
                check(0 <= start < stop <= length // 4096 and end <= len(data), line)
                stream.seek(start * 4096)
                stream.write(data[pos:end])
                pos = end
    check(pos == len(data), "Unused Brotli output")


def image_from(src, a, part):
    length, expected = RESULT[part]
    image = a.out / ("squashfs.img" if part == "squashfs" else "system.raw.img")
    a.out.mkdir(parents=True, exist_ok=True)
    if not image.exists():
        if part == "system":
            try:
                import brotli
            except ImportError:
                raise SystemExit("Install Brotli with python -m pip install Brotli")
        with image.open("xb") as stream:
            if part == "squashfs":
                stream.write(read(src, "squashfs.img"))
            else:
                ext4(src, part, stream, length)
    check(image.stat().st_size == length and digest(image) == expected, f"Bad image. Use a fresh --out directory for {part}")
    print(f"{image}  {expected}", flush=True)
    if a.extract:
        exe = a.seven_zip or shutil.which("7zz") or shutil.which("7z")
        if not exe and Path("C:/Program Files/7-Zip/7z.exe").is_file():
            exe = "C:/Program Files/7-Zip/7z.exe"
        check(exe, "Install 7-Zip or use --seven-zip PATH")
        folder = a.out / ("unpacked_" + part)
        folder.mkdir(exist_ok=False)
        # Export links as metadata, even on hosts that can create Unix links.
        listing = subprocess.run([exe, "l", "-ba", "-slt", "-sccUTF-8", str(image.resolve())],
                                 check=True, stdout=subprocess.PIPE, encoding="utf-8").stdout
        links = {}
        for record in listing.split("\n\n"):
            fields = dict(line.split(" = ", 1) for line in record.splitlines() if " = " in line)
            if fields.get("Mode", "").startswith("l"):
                links[fields["Path"]] = fields["Symbolic Link"]
        check(len(links) == (168 if part == "system" else 0), "Unexpected symlink count. Check 7-Zip version")
        skip = []
        if links:
            with (a.out / "system-symlinks.json").open("x", encoding="utf-8") as f:
                json.dump(links, f, indent=2)
            skip = ["-x!" + name for name in links]
        subprocess.run([exe, "x", str(image.resolve()), "-o" + str(folder.resolve()),
                        "-aos", "-bsp0", "-spd", *skip], check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task", choices=("all", "verify", "metadata", "blocks", "vendor", "sdrh", *RESULT))
    parser.add_argument("--out", type=Path, default=Path("work/fs"))
    parser.add_argument("--extract", action="store_true", help="Also expand image files with 7-Zip")
    parser.add_argument("--seven-zip", help="Path to installed 7z or 7zz executable")
    a = parser.parse_args()
    check(digest(ARCHIVE) == EXPECTED, "Missing or damaged open archive. Run git lfs pull.")
    global INDEX
    INDEX = json.loads((FOLDER / "ota-files.json").read_text(encoding="utf-8"))
    with ZipFile(ARCHIVE) as src:
        check(len(src.namelist()) == len(INDEX) == 68 and set(src.namelist()) == set(INDEX), "Entry list")
        if a.task == "verify":
            for name in INDEX:
                read(src, name)
            print("Verified 68 open archive entries")
            return
        selected = ("metadata", "vendor", "system", "squashfs") if a.task == "all" else (a.task,)
        for part in selected:
            if part in RESULT:
                image_from(src, a, part)
            else:
                files(src, part, a.out / part)


if __name__ == "__main__":
    main()
