"""Validate Kept catalog JSON files and report family and rarity counts."""

import argparse
from collections import Counter
import json
from pathlib import Path
import sys
import unicodedata


FAMILIES = ("sky", "love", "sense", "food", "season", "quiet", "first", "magic")
RARITIES = ("c", "s", "r", "l")
CHOICES = {
    "f": FAMILIES,
    "rar": RARITIES,
    "seasonWindow": ("year-round", "spring", "summer", "autumn", "winter"),
    "dependency": ("none", "weather", "astronomy"),
    "predictability": ("available", "scheduled", "forecastable", "unpredictable"),
}
FIELDS = {"n", "en", "kr", "region", "boardRequired", *CHOICES}
ECLIPSE = ("A total solar eclipse.", "개기일식.")


def unique_object(pairs):
    entry = {}
    for key, value in pairs:
        if key in entry:
            raise ValueError(f"duplicate JSON field {key!r}")
        entry[key] = value
    return entry


def text_key(value):
    return unicodedata.normalize("NFC", " ".join(value.split()).casefold())


def check_entry(entry, location, seen):
    if not isinstance(entry, dict):
        return ["expected an entry object"]

    errors = []
    missing = FIELDS - entry.keys()
    extra = entry.keys() - FIELDS
    if missing:
        errors.append(f"missing fields: {', '.join(sorted(missing))}")
    if extra:
        errors.append(f"unknown fields: {', '.join(sorted(extra))}")

    for field, choices in CHOICES.items():
        if field in entry and entry[field] not in choices:
            errors.append(f"{field} must be one of: {', '.join(choices)}")

    for field in ("en", "kr", "region"):
        if field in entry:
            value = entry[field]
            if not isinstance(value, str) or not value.strip():
                errors.append(f"{field} must be a non-blank string")

    number = entry.get("n")
    if "n" in entry:
        if type(number) is not int or not 1 <= number <= 999:
            errors.append("n must be an integer from 1 to 999")
        elif number in (1, 500):
            errors.append(f"n={number} is reserved and must stay unused")
        elif number == 999 and (entry.get("en"), entry.get("kr")) != ECLIPSE:
            errors.append("n=999 is reserved for the total solar eclipse pair")

    board_required = entry.get("boardRequired")
    if "boardRequired" in entry and type(board_required) is not bool:
        errors.append("boardRequired must be a boolean")
    if board_required is True:
        rarity = entry.get("rar")
        predictability = entry.get("predictability")
        if rarity == "l":
            errors.append("legendary entries cannot be required on a board")
        if rarity == "r" and predictability not in ("scheduled", "forecastable"):
            errors.append("a required rare entry must be scheduled or forecastable")

    keys = []
    if type(number) is int:
        keys.append(("n", number))
    for field in ("en", "kr"):
        value = entry.get(field)
        if isinstance(value, str) and value.strip():
            keys.append((field, text_key(value)))

    for field, key in keys:
        first_location = seen[field].setdefault(key, location)
        if first_location != location:
            errors.append(f"duplicate {field} {entry[field]!r}, first seen at {first_location}")

    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", type=Path, metavar="file")
    args = parser.parse_args()
    if not args.files:
        parser.print_usage(sys.stderr)
        print("Provide at least one catalog file.", file=sys.stderr)
        return 1

    seen = {"n": {}, "en": {}, "kr": {}}
    families = Counter()
    rarities = Counter()
    failed = False

    for file_number, path in enumerate(args.files, start=1):
        try:
            entries = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object)
            if not isinstance(entries, list):
                raise ValueError("expected a top-level JSON array")
        except (OSError, ValueError, RecursionError) as error:
            print(f"{path}: {error}", file=sys.stderr)
            failed = True
            continue

        for index, entry in enumerate(entries, start=1):
            location = f"{path} (input {file_number}, entry {index})"
            errors = check_entry(entry, location, seen)
            if errors:
                for error in errors:
                    print(f"{location}: {error}", file=sys.stderr)
                failed = True
            if isinstance(entry, dict):
                family = entry.get("f")
                rarity = entry.get("rar")
                if family in FAMILIES:
                    families[family] += 1
                if rarity in RARITIES:
                    rarities[rarity] += 1

    print("Family counts:", ", ".join(f"{family}={families[family]}" for family in FAMILIES))
    print("Rarity counts:", ", ".join(f"{rarity}={rarities[rarity]}" for rarity in RARITIES))
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
