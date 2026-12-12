"""Placeholder test so CI runs while there is no application code yet."""

import sys


def test_python_version_is_supported() -> None:
    assert sys.version_info >= (3, 12)
