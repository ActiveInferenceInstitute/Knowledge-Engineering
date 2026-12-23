"""The scraper's PDF reader must work with pypdf and with PyPDF2 < 3.0.

The legacy branch is what makes the documented PyPDF2 fallback true, and no
other test reaches it: the scraper regressions inject a fake ``pdfReader``.
"""

from __future__ import annotations

import importlib.util
import sys
import types
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MODULE_PATH = ROOT / "Literature_Analysis" / "PDF_Scrape" / "pdfReader.py"


def load_module():
    """Import the real scraper module, with a stub backend if none is installed."""
    if "pypdf" not in sys.modules:
        stub = types.ModuleType("pypdf")
        stub.PdfReader = object  # type: ignore[attr-defined]
        sys.modules["pypdf"] = stub
    spec = importlib.util.spec_from_file_location("pdfReader_under_test", MODULE_PATH)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


class LegacyPage:
    def extractText(self) -> str:
        return "legacy"


class LegacyReader:
    """PyPDF2 < 3.0 shape: no ``pages``, only numbered accessors."""

    def __init__(self, path: object) -> None:
        self.path = path

    def getNumPages(self) -> int:
        return 2

    def getPage(self, index: int) -> LegacyPage:
        return LegacyPage()


class ModernPage:
    def extract_text(self) -> str:
        return "modern "


class ModernReader:
    def __init__(self, path: object) -> None:
        self.path = path
        self.pages = [ModernPage(), ModernPage()]


class PdfReaderTests(unittest.TestCase):
    def test_legacy_fallback_reads_pages_through_get_page(self) -> None:
        module = load_module()
        module.PdfReader = LegacyReader
        self.assertEqual(module.extractPDFtext("ignored"), "legacy" * 2)

    def test_modern_reader_reads_the_pages_attribute(self) -> None:
        module = load_module()
        module.PdfReader = ModernReader
        self.assertEqual(module.extractPDFtext("ignored"), "modern modern ")


if __name__ == "__main__":
    unittest.main()
