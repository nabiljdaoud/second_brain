import re
from types import SimpleNamespace

import pytest
from loguru import logger

from secondbrain.app import LOG_TEMPLATE, configure_logging, log_format, main

GREETING = "Hello from secondbrain!"

LINE_PATTERN = re.compile(
    r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2} \| INF \| "
    r"secondbrain\.app:main:\d+ \| " + re.escape(GREETING) + r"$"
)

MILLISECONDS_PATTERN = re.compile(r"\d{2}:\d{2}:\d{2}\.\d+")


def greeting_line(text):
    """Return the single logged line containing the greeting."""
    lines = [line for line in text.splitlines() if GREETING in line]
    assert len(lines) == 1, f"expected exactly one greeting line, got {lines!r}"
    return lines[0]


def test_main_logs_greeting(capfd):
    main()
    captured = capfd.readouterr()
    assert GREETING in captured.err


def test_console_line_matches_target_format(capfd):
    main()
    line = greeting_line(capfd.readouterr().err)
    assert LINE_PATTERN.match(line), f"unexpected console line: {line!r}"


def test_console_line_has_no_milliseconds(capfd):
    main()
    line = greeting_line(capfd.readouterr().err)
    assert not MILLISECONDS_PATTERN.search(line)


def test_console_line_uses_a_single_delimiter(capfd):
    main()
    line = greeting_line(capfd.readouterr().err)
    assert " - " not in line
    assert len(line.split(" | ")) == 4


def test_file_line_matches_console_format(capfd, log_file):
    main()
    console_line = greeting_line(capfd.readouterr().err)
    file_line = greeting_line(log_file.read_text())
    assert LINE_PATTERN.match(file_line), f"unexpected file line: {file_line!r}"
    assert file_line == console_line


@pytest.mark.parametrize(
    ("level_name", "expected"),
    [
        ("TRACE", "TRC"),
        ("DEBUG", "DBG"),
        ("INFO", "INF"),
        ("SUCCESS", "SUC"),
        ("WARNING", "WRN"),
        ("ERROR", "ERR"),
        ("CRITICAL", "CRT"),
        ("NOTICE", "NOT"),
    ],
)
def test_log_format_abbreviates_level(level_name, expected):
    record = {"level": SimpleNamespace(name=level_name)}
    assert log_format(record) == LOG_TEMPLATE
    assert record["level_short"] == expected


def test_traceback_is_still_rendered(capfd):
    configure_logging()
    try:
        raise ValueError("boom")
    except ValueError:
        logger.exception("exploded")
    captured = capfd.readouterr()
    assert "Traceback (most recent call last):" in captured.err
    assert "ValueError: boom" in captured.err
