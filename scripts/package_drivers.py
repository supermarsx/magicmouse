"""Verify the checked-in installers and stage an unmodified distribution."""
import hashlib
from pathlib import Path
import shutil
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
DRIVERS = {
    "magicmouse1_AppleWirelessMouse64.exe":
        "dfb4980f1ecbbd1ac9c90db435572480f040d185a84d7e96cb116b03e7f0c584",
    "magicmouse2_AppleWirelessMouse64.exe":
        "70a56dee6efac4032521a383ee85686fa71f2c2fdd637f05c87d74c48b6b6ebb",
}


def main() -> None:
    output = Path(sys.argv[1])
    originals = {name: (ROOT / name).read_bytes() for name in DRIVERS}
    for name, data in originals.items():
        if hashlib.sha256(data).hexdigest() != DRIVERS[name]:
            raise SystemExit(f"SHA-256 mismatch: {name}")

    output.mkdir(parents=True, exist_ok=False)
    for name in DRIVERS:
        shutil.copyfile(ROOT / name, output / name)

    bundle = output / "magicmouse-windows-x64.zip"
    with zipfile.ZipFile(bundle, "x", compression=zipfile.ZIP_DEFLATED) as archive:
        for name, data in originals.items():
            entry = zipfile.ZipInfo(name)  # Stable timestamp; only the two EXEs.
            archive.writestr(entry, data, compress_type=zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(bundle) as archive:
        if archive.namelist() != list(DRIVERS):
            raise SystemExit("Unexpected ZIP contents")
        for name, data in originals.items():
            if archive.read(name) != data or (output / name).read_bytes() != data:
                raise SystemExit(f"Staged bytes changed: {name}")

    checksums = []
    for path in sorted(output.iterdir()):
        checksums.append(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.name}")
    (output / "SHA256SUMS.txt").write_text("\n".join(checksums) + "\n", encoding="ascii")


if __name__ == "__main__":
    main()
