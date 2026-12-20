"""Structural & bilingual parity checks for the CronoHash specification repository."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INLINE_LINK = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
FENCED = re.compile(r"^(```|~~~).*?^\1\s*$", re.M | re.S)


class TestCronoHashSpecIntegrity(unittest.TestCase):
    def test_required_files_and_bilingual_pairs_exist(self) -> None:
        required = (
            "LICENSE",
            "SECURITY.md",
            "README.md",
            "README.pt-BR.md",
            "CRONOHASH.md",
            "CRONOHASH.pt-BR.md",
            "REVIEW_CHECKLIST.md",
            "REVIEW_CHECKLIST.pt-BR.md",
            "DISCUSSION.md",
        )
        for rel in required:
            path = ROOT / rel
            self.assertTrue(path.is_file(), f"arquivo obrigatório ausente: {rel}")
            self.assertGreater(path.stat().st_size, 100, f"arquivo vazio/curto demais: {rel}")

    def test_relative_markdown_links_resolve(self) -> None:
        for md_path in sorted(ROOT.glob("*.md")):
            cleaned = FENCED.sub("", md_path.read_text(encoding="utf-8"))
            for raw_target in INLINE_LINK.findall(cleaned):
                target = raw_target.strip().split("#", 1)[0].split("?", 1)[0]
                if not target or "://" in target or target.startswith("mailto:"):
                    continue
                resolved = (md_path.parent / target).resolve()
                self.assertTrue(
                    resolved.exists(),
                    f"link quebrado em {md_path.name}: {raw_target!r}",
                )


if __name__ == "__main__":
    unittest.main()
