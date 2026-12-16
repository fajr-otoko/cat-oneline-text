"""Gate tests for the one-line cat text entry."""
import os
import subprocess
import sys
import tempfile


def test_entry_gate() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
        subprocess.run([sys.executable, "main.py"], check=True, env=env)
        text = open(os.path.join(tmp, "entry.txt"), encoding="utf-8").read()
    assert 1 <= len(text) <= 120, len(text)
    assert "\n" not in text
    assert text.strip() == text
    assert text == (
        "urgent: i ate a bug. stay awake with me in case it had a family "
        "and they know where we live"
    )


if __name__ == "__main__":
    test_entry_gate()
    print("1 passed")
