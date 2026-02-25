#!/usr/bin/env python3
from __future__ import annotations

import sys
from pathlib import Path


def _run() -> int:
    root = Path(__file__).resolve().parent
    src = root / "src"
    if str(src) not in sys.path:
        sys.path.insert(0, str(src))

    from nbdraw.cli import main_legacy
    from nbdraw.exceptions import GrsAIError

    try:
        return main_legacy()
    except GrsAIError as exc:
        print(f"调用失败：{exc}", file=sys.stderr, flush=True)
        raise SystemExit(2) from exc


if __name__ == "__main__":
    raise SystemExit(_run())
