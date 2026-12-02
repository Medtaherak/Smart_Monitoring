"""Verify a package against its SHA256SUMS manifest."""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path


def verify_package(package: Path, checksums: Path) -> None:
    """Raise ValueError if the manifest is malformed or the digest differs."""
    package = package.resolve()
    checksums = checksums.resolve()
    if not package.is_file():
        raise FileNotFoundError(f"Package not found: {package}")
    if not checksums.is_file():
        raise FileNotFoundError(f"Checksum manifest not found: {checksums}")

    entries = checksums.read_text(encoding="ascii").splitlines()
    expected_line = f"{hashlib.sha256(package.read_bytes()).hexdigest()}  {package.name}"
    if entries != [expected_line]:
        raise ValueError(f"Checksum verification failed for {package.name}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--package", type=Path, default=Path("dist/smart-monitoring-simulation.zip"))
    parser.add_argument("--checksums", type=Path, default=Path("dist/SHA256SUMS"))
    args = parser.parse_args()
    verify_package(args.package, args.checksums)
    print(f"SHA-256 verified: {args.package}")


if __name__ == "__main__":
    main()
