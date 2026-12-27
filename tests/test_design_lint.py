"""Static design lint: each rule passes a good page and fails a bad one."""
import struct
import sys
import tempfile
import unittest
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests" / "fixtures" / "design-lint"
sys.path.insert(0, str(ROOT / "tools"))

import imn_design_lint as lint  # noqa: E402


def errors(name: str) -> set[str]:
    html = (FIXTURES / name).read_text(encoding="utf-8")
    return {rule for rule, level, _, _ in lint.lint_page(name, html) if level == "ERROR"}


def png(width: int, height: int) -> bytes:
    def chunk(kind: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))

    header = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    pixels = zlib.compress((b"\x00" * (width * 3 + 1)) * height)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header) + chunk(b"IDAT", pixels) + chunk(b"IEND", b"")


class DesignLintTests(unittest.TestCase):
    def test_passing_page_has_no_errors(self):
        self.assertEqual(errors("pass.html"), set())

    def test_imn_001_missing_stylesheet_and_override(self):
        self.assertEqual(errors("imn-001-fail.html"), {"IMN-001"})
        html = (FIXTURES / "imn-001-fail.html").read_text(encoding="utf-8")
        self.assertIn("CANDIDATE", [level for _, level, _, _ in lint.lint_page("page", html)])

    def test_imn_002_inline_style(self):
        self.assertEqual(errors("imn-002-fail.html"), {"IMN-002"})

    def test_imn_002_allows_only_bar_pct(self):
        self.assertEqual(errors("imn-002-bar-pass.html"), set())
        self.assertEqual(errors("imn-002-bar-fail.html"), {"IMN-002"})

    def test_imn_009_image_attributes(self):
        self.assertEqual(errors("imn-009-fail.html"), {"IMN-009"})

    def test_imn_009_featured_image_ratio(self):
        with tempfile.TemporaryDirectory() as folder:
            for name, size, expected in (("good.png", (1200, 630), []), ("square.png", (1200, 1200), ["ERROR"])):
                path = Path(folder) / name
                path.write_bytes(png(*size))
                self.assertEqual([f[1] for f in lint.lint_featured(name, path, set())], expected, name)

    def test_exit_code_fails_only_on_errors(self):
        for name, expected in (("pass.html", 0), ("imn-002-fail.html", 1)):
            with tempfile.TemporaryDirectory() as folder:
                (Path(folder) / "index.html").write_bytes((FIXTURES / name).read_bytes())
                self.assertEqual(lint.main([folder]), expected, name)

    def test_publishing_gates_run_the_static_lint(self):
        command = "python3 tools/imn_design_lint.py"
        for gate in ("netlify.toml", ".github/workflows/pages.yml"):
            self.assertIn(command, (ROOT / gate).read_text(encoding="utf-8"), gate)


if __name__ == "__main__":
    unittest.main()
