"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import envscout


def test_version_is_set() -> None:
    assert envscout.__version__
