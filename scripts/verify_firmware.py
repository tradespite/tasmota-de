#!/usr/bin/env python3
"""Check that a firmware file is a German Tasmota build for the expected chip."""

import argparse
import gzip
import sys
from pathlib import Path

IMAGE_MAGIC = 0xE9
MIN_SIZE = 300_000

# ESP8266 images have no chip ID in their header.
CHIPS = {
    "esp8266": {"id": None, "max_size": 1_000_000},
    "esp32": {"id": 0, "max_size": 2880 * 1024},
    "esp32s2": {"id": 2, "max_size": 2880 * 1024},
    "esp32c3": {"id": 5, "max_size": 2880 * 1024},
    "esp32s3": {"id": 9, "max_size": 2880 * 1024},
    "esp32c6": {"id": 13, "max_size": 2880 * 1024},
}

GERMAN_TEXT = "Hauptmenü"
ENGLISH_TEXT = "Main Menu"


def find_problems(image: bytes, chip: str, ota_url: str) -> list[str]:
    expected = CHIPS[chip]
    problems = []
    if len(image) < MIN_SIZE:
        problems.append(f"image is too small ({len(image)} bytes)")
    if len(image) > expected["max_size"]:
        problems.append(f"image is too large ({len(image)} bytes, max {expected['max_size']})")
    if image[:1] != bytes([IMAGE_MAGIC]):
        problems.append("not an ESP firmware image")
    elif expected["id"] is not None:
        chip_id = int.from_bytes(image[12:14], "little")
        if chip_id != expected["id"]:
            problems.append(f"built for chip ID {chip_id}, expected {expected['id']} ({chip})")
    if GERMAN_TEXT.encode() not in image:
        problems.append(f"German text '{GERMAN_TEXT}' not found")
    if ENGLISH_TEXT.encode() in image:
        problems.append(f"English text '{ENGLISH_TEXT}' found")
    if ota_url.encode() + b"\0" not in image:
        problems.append(f"default OTA URL is not {ota_url}")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--chip", choices=CHIPS, required=True)
    parser.add_argument("--ota-url", required=True)
    args = parser.parse_args()

    data = args.file.read_bytes()
    image = gzip.decompress(data) if args.file.suffix == ".gz" else data

    problems = find_problems(image, args.chip, args.ota_url)
    for problem in problems:
        print(f"{args.file.name}: {problem}", file=sys.stderr)
    if not problems:
        print(f"{args.file.name}: OK ({len(image)} bytes)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
