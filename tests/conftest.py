"""Shared test fixtures."""

import pytest
from loguru import logger


@pytest.fixture(autouse=True)
def log_file(tmp_path, monkeypatch):
    """Point ``LOG_FILE`` at a temporary path and expose it to the test."""
    path = tmp_path / "test.log"
    monkeypatch.setenv("LOG_FILE", str(path))
    yield path
    logger.remove()
