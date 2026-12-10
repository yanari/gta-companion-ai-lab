"""Checks that the environment was set up the way ADR 0001 decides."""

import sys


def test_python_is_3_12():
    assert sys.version_info[:2] == (3, 12)
