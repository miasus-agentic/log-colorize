#!/usr/bin/env python3
"""Tests for log-colorize."""

import subprocess
import sys


def run_colorize(input_text):
    """Run log_colorize.py with given input and return output."""
    result = subprocess.run(
        [sys.executable, "log_colorize.py"],
        input=input_text,
        capture_output=True,
        text=True,
    )
    return result.stdout


def test_info_line():
    output = run_colorize("INFO Server started\n")
    assert "\033[1;32m" in output, "INFO should be green"
    assert "Server started" in output


def test_error_line():
    output = run_colorize("ERROR Something broke\n")
    assert "\033[1;31m" in output, "ERROR should be red"
    assert "Something broke" in output


def test_warn_line():
    output = run_colorize("WARN Careful now\n")
    assert "\033[1;33m" in output, "WARN should be yellow"


def test_debug_line():
    output = run_colorize("DEBUG Verbose info\n")
    assert "\033[2;37m" in output, "DEBUG should be dim gray"


def test_critical_line():
    output = run_colorize("CRITICAL System down\n")
    assert "\033[1;97;41m" in output, "CRITICAL should be white on red"


def test_no_level():
    output = run_colorize("Just some random text\n")
    assert "\033[" not in output, "No level means no color"


def test_case_insensitive():
    output = run_colorize("error lowercase error\n")
    assert "\033[1;31m" in output, "Should match case-insensitive"


def test_mixed_lines():
    lines = "INFO Starting\nERROR Failed\nDEBUG Detail\nWARN Watch out\n"
    output = run_colorize(lines)
    assert "\033[1;32m" in output  # INFO
    assert "\033[1;31m" in output  # ERROR
    assert "\033[2;37m" in output  # DEBUG
    assert "\033[1;33m" in output  # WARN


def test_timestamped_log():
    line = "2026-01-15 10:23:45 INFO  Server started on port 8080\n"
    output = run_colorize(line)
    assert "\033[1;32m" in output
    assert "Server started on port 8080" in output


if __name__ == "__main__":
    tests = [v for k, v in globals().items() if k.startswith("test_")]
    passed = 0
    failed = 0
    for test in tests:
        try:
            test()
            print(f"  ✓ {test.__name__}")
            passed += 1
        except AssertionError as e:
            print(f"  ✗ {test.__name__}: {e}")
            failed += 1
    print(f"\n{passed} passed, {failed} failed")
    sys.exit(1 if failed else 0)
