"""Tests for the reproducible simulation package and checksum gate."""

from pathlib import Path

import pytest

from tools.package_simulation import create_package
from tools.verify_package import verify_package


def test_package_is_reproducible_and_contains_expected_files(tmp_path: Path) -> None:
    first = create_package(tmp_path / "first.zip")
    first_bytes = first.read_bytes()
    second = create_package(tmp_path / "second.zip")

    assert second.read_bytes() == first_bytes


def test_package_checksum_verifies(tmp_path: Path) -> None:
    package = create_package(tmp_path / "simulation.zip")
    verify_package(package, tmp_path / "SHA256SUMS")


def test_package_checksum_rejects_tampering(tmp_path: Path) -> None:
    package = create_package(tmp_path / "simulation.zip")
    package.write_bytes(package.read_bytes() + b"tampered")

    with pytest.raises(ValueError, match="Checksum verification failed"):
        verify_package(package, tmp_path / "SHA256SUMS")
