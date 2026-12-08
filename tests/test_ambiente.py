"""Confere se o ambiente foi preparado como o ADR 0001 decide."""

import sys


def test_python_e_3_12():
    assert sys.version_info[:2] == (3, 12)
