"""Project rules, checked: library modules don't print, files stay short, only store.py opens files."""

import ast
import unittest
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / "src" / "tally"


def calls(path: Path, name: str) -> list[int]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return [n.lineno for n in ast.walk(tree)
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == name]


class RulesTest(unittest.TestCase):
    def test_library_modules_do_not_print(self):
        for path in SRC.glob("*.py"):
            if path.name != "cli.py":
                lines = calls(path, "print")
                self.assertFalse(lines, f"{path.name} calls print() on lines {lines}: "
                                        "log with logging.getLogger(__name__) instead")

    def test_files_stay_under_300_lines(self):
        for path in SRC.glob("*.py"):
            n = len(path.read_text(encoding="utf-8").splitlines())
            self.assertLess(n, 300, f"{path.name} has {n} lines: split it by responsibility")

    def test_only_store_opens_files(self):
        for path in SRC.glob("*.py"):
            if path.name != "store.py":
                lines = calls(path, "open")
                self.assertFalse(lines, f"{path.name} opens files on lines {lines}: go through store.py")


if __name__ == "__main__":
    unittest.main()
