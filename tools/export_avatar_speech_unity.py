#!/usr/bin/env python3
"""Convert the recovered avatar speech catalog to an array-based Unity TextAsset."""

import argparse
import json
from pathlib import Path


def unity_catalog(data):
    languages = ("en", "id", "pt", "es")
    return {
        "groups": [
            {
                "category": category,
                "subcategory": subcategory,
                "phrases": [
                    {
                        "id": item["id"],
                        **{("indonesian" if lang == "id" else lang): item["texts"].get(lang, "") for lang in languages},
                        "animationName": item["animationName"] or "",
                    }
                    for item in phrases
                ],
            }
            for category, subcategories in data["categories"].items()
            for subcategory, phrases in subcategories.items()
            if phrases
        ]
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("target", type=Path)
    args = parser.parse_args()
    result = unity_catalog(json.loads(args.source.read_text(encoding="utf-8")))
    args.target.write_text(json.dumps(result, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
