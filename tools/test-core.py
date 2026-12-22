#!/usr/bin/env python3
"""Tests the core modules in a package of their own, without the application.

`sable test` builds the whole package first, Anbu and the application with
it, which takes more memory than a CI runner has (Rikarin/Sable#1408). The
tests and the doc examples are the core modules' (package.sb's `.core`),
which need neither, so this writes a package of those and tests/ alone in
target/core-tests and runs `sable test --doc` there.

Workaround, undone by SableLang/Den#231.

usage: python3 -I tools/test-core.py [options of sable test]

SABLE names the sable command, as it does for Den.
"""

import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLACE = ROOT / "target" / "core-tests"

MANIFEST = """import Sable.Build

// Written by tools/test-core.py.
let manifest = Package {{
    name: "den-core",
    version: "0.1.0",
    edition: {edition},
    publish: false,
    targets: [.library(path: "src/lib.sb")],
    modules: [{modules}],
}}
"""


def main():
    package = (ROOT / "package.sb").read_text(encoding="utf-8")
    modules = re.findall(r'^\s*\.core\("([\w.]+)"\)', package, re.M)
    edition = re.search(r"^\s*edition: (\d+)", package, re.M)
    if not modules or not edition:
        sys.exit("test-core: package.sb names no core modules or no edition")

    # target/ inside it stays: what was built is used again.
    for name in ["src", "tests"]:
        shutil.rmtree(PLACE / name, ignore_errors=True)

    for module in modules:
        shutil.copytree(ROOT / "src" / module, PLACE / "src" / module)

    shutil.copytree(ROOT / "tests", PLACE / "tests")
    # What a test compares Den's own colours with.
    (PLACE / "ui").mkdir(exist_ok=True)
    shutil.copy(ROOT / "ui" / "theme.acss", PLACE / "ui")
    shutil.copy(ROOT / "sable-toolchain", PLACE)
    # What a test compares a new application's pins with.
    shutil.copy(ROOT / "package.sb", PLACE / "den-package.sb")
    (PLACE / "src" / "lib.sb").write_text("module DenCore\n", encoding="utf-8")
    text = MANIFEST.format(edition=edition[1], modules=", ".join(f'.core("{each}")' for each in modules))
    (PLACE / "package.sb").write_text(text, encoding="utf-8")

    # On Windows it is a sable.cmd, which only its whole path starts.
    sable = os.environ.get("SABLE") or shutil.which("sable") or "sable"
    sys.exit(subprocess.run([sable, "test", "--doc", *sys.argv[1:]], cwd=PLACE).returncode)


if __name__ == "__main__":
    main()
