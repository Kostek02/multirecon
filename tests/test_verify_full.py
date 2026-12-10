"""Tests for multirecon --verify-full."""

from __future__ import annotations

import pytest

from mrf.console.verify_full import run_verify_full, verify_full_passed


@pytest.mark.slow
def test_verify_full_smoke():
    steps = run_verify_full()
    assert verify_full_passed(steps), [s for s in steps if not s.passed]
