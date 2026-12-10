"""Retry helpers for flaky filesystems (e.g. iCloud-synced Desktop volumes)."""

from __future__ import annotations

import shutil
import time
from collections.abc import Callable
from pathlib import Path
from typing import TypeVar

T = TypeVar("T")

_DEFAULT_RETRIES = 5
_DEFAULT_DELAY_S = 2.0


def retry_os(
    fn: Callable[[], T],
    *,
    retries: int = _DEFAULT_RETRIES,
    delay_s: float = _DEFAULT_DELAY_S,
) -> T:
    last: OSError | None = None
    for attempt in range(retries):
        try:
            return fn()
        except OSError as exc:
            last = exc
            if attempt + 1 < retries:
                time.sleep(delay_s * (attempt + 1))
    assert last is not None
    raise last


def copy2(src: Path, dest: Path) -> None:
    def _copy() -> None:
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dest)

    retry_os(_copy)


def write_text(path: Path, data: str, *, encoding: str = "utf-8") -> None:
    def _write() -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(data, encoding=encoding)

    retry_os(_write)


def write_bytes(path: Path, data: bytes) -> None:
    def _write() -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)

    retry_os(_write)
