#!/usr/bin/env python3
"""Indexe (ou réindexe, de façon incrémentale) le corpus actif : data/corpus -> data/index.

Usage : .venv/bin/python scripts/indexer.py [--forcer]
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from studio import index  # noqa: E402

if __name__ == "__main__":
    bilan = index.indexer(forcer="--forcer" in sys.argv, journal=lambda m: print(m, flush=True))
    print(json.dumps(bilan, ensure_ascii=False, indent=2))
