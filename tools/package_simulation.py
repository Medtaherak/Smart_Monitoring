"""Package the Python simulation and write its SHA-256 checksum."""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
PACKAGE_FILES = (
    Path("README.md"),
    Path("Simulation/detection.py"),
    Path("Simulation/simulation_esp8266.py"),
    Path("Simulation/requirements.txt"),
)


def create_package(output: Path) -> Path:
    """Create a reproducible ZIP containing the simulation runtime."""
    output = output.resolve()
    output.parent.mkdir(parents=True, exist_ok=True)

    missing = [path.as_posix() for path in PACKAGE_FILES if not (ROOT / path).is_file()]
    if missing:
        raise FileNotFoundError(f"Package input files are missing: {', '.join(missing)}")

    with ZipFile(output, "w", compression=ZIP_DEFLATED) as archive:
        for path in PACKAGE_FILES:
            info = ZipInfo(path.as_posix(), date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, (ROOT / path).read_bytes())

    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    checksum_path = output.parent / "SHA256SUMS"
    checksum_path.write_text(f"{digest}  {output.name}\n", encoding="ascii")
    return output


def main() -> None:
    """Parse the output path and build the package."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("dist/smart-monitoring-simulation.zip"),
        help="path for the generated ZIP package",
    )
    args = parser.parse_args()
    package = create_package(args.output)
    print(f"Package created: {package}")
    print(f"SHA-256 recorded in: {package.parent / 'SHA256SUMS'}")


if __name__ == "__main__":
    main()
