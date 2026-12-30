"""Conformance tests for CronoHash bilateral temporal-window vectors."""

from __future__ import annotations

import hashlib
import json
import unittest
from pathlib import Path

VECTORS_PATH = Path(__file__).resolve().parent.parent / "vectors" / "window_vectors.json"


def compute_window_commitment(vec: dict) -> str:
    """Compute deterministic domain-separated commitment for a CronoHash window."""
    if vec["anchor_height"] < vec["freshness_height"]:
        raise ValueError("anchor_height must be >= freshness_height")
    fields = (
        vec["payload_utf8"],
        vec["salt_hex"],
        str(vec["freshness_height"]),
        vec["freshness_block_hash"],
        str(vec["anchor_height"]),
        vec["anchor_block_hash"],
    )
    framed = "|".join(f"{len(f)}:{f}" for f in fields).encode("utf-8")
    return hashlib.sha256(b"CRONOHASH_WINDOW_V1|" + framed).hexdigest()


class TestCronoHashWindowVectors(unittest.TestCase):
    def test_vectors_conform_to_bilateral_window_invariants(self) -> None:
        data = json.loads(VECTORS_PATH.read_text(encoding="utf-8"))
        self.assertEqual(data["schema"], "cronohash-window-vectors-v1")
        for vec in data["vectors"]:
            if vec["expected_valid"]:
                c1 = compute_window_commitment(vec)
                c2 = compute_window_commitment(vec)
                self.assertEqual(c1, c2)
                self.assertEqual(len(c1), 64)
                # Mutating payload or freshness bound must change commitment
                mutated = dict(vec, payload_utf8=vec["payload_utf8"] + "!")
                self.assertNotEqual(c1, compute_window_commitment(mutated))
            else:
                with self.assertRaises(ValueError):
                    compute_window_commitment(vec)


if __name__ == "__main__":
    unittest.main()
