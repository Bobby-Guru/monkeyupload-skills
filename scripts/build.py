"""Build deterministic skill-only ZIPs using Python's standard library."""
from hashlib import sha256
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo
from validate import ROOT, validate

def build():
    output = ROOT / "dist"
    output.mkdir(exist_ok=True)
    sums = []
    for item, folder in validate():
        archive = output / item["archive"]
        if archive.name != item["archive"] or archive.suffix != ".zip":
            raise ValueError("Archive name must be a ZIP basename")
        entries = []
        for path in sorted(folder.rglob("*")):
            if path.is_file() and "__pycache__" not in path.parts:
                entries.append((folder.name + "/" + path.relative_to(folder).as_posix(), path.read_bytes()))
        with ZipFile(archive, "w", compression=ZIP_DEFLATED) as z:
            for name, content in entries:
                info = ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
                info.compress_type = ZIP_DEFLATED
                info.external_attr = 0o100644 << 16
                z.writestr(info, content)
        with ZipFile(archive) as z:
            if z.testzip() is not None or len(z.namelist()) != len(entries):
                raise ValueError("Archive integrity failed")
            if folder.name + "/SKILL.md" not in z.namelist():
                raise ValueError("Missing skill entrypoint")
        digest = sha256(archive.read_bytes()).hexdigest()
        sums.append(f"{digest}  {archive.name}")
        print(f"{archive.name}: {len(entries)} files, {archive.stat().st_size} bytes, SHA256 {digest}")
    (output / "SHA256SUMS").write_text("\n".join(sums) + "\n", encoding="utf-8")
    return output

if __name__ == "__main__":
    build()
