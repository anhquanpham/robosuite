"""Inner robosuite package directory (``.../robosuite/robosuite``).

PEP 660 editable installs often set the top-level :mod:`robosuite` ``__file__`` to ``None``.
This path is derived from this module's location and stays valid.
"""

from __future__ import annotations

from pathlib import Path


def inner_pkg_root() -> Path:
    # .../robosuite/robosuite/utils/<this file> -> parents[2] == inner package root
    return Path(__file__).resolve().parent.parent
