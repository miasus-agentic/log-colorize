#!/usr/bin/env python3
"""
log-colorize: Colorize log output from stdin based on log level patterns.

Usage:
    cat app.log | python log_colorize.py
    tail -f /var/log/syslog | python log_colorize.py
    python log_colorize.py < app.log

Supports: ERROR, WARN/WARNING, INFO, DEBUG, TRACE, FATAL, NOTICE, CRITICAL
"""

import re
import sys

# ANSI color codes
COLORS = {
    "FATAL":    "\033[1;97;41m",  # Bold white on red background
    "CRITICAL": "\033[1;97;41m",  # Bold white on red background
    "ERROR":    "\033[1;31m",     # Bold red
    "WARN":     "\033[1;33m",     # Bold yellow
    "WARNING":  "\033[1;33m",     # Bold yellow
    "NOTICE":   "\033[1;36m",     # Bold cyan
    "INFO":     "\033[1;32m",     # Bold green
    "DEBUG":    "\033[2;37m",     # Dim gray
    "TRACE":    "\033[2;90m",     # Dark gray
}

RESET = "\033[0m"

# Precompiled pattern to match log levels (case-insensitive)
LEVEL_PATTERN = re.compile(
    r'\b(FATAL|CRITICAL|ERROR|WARN(?:ING)?|NOTICE|INFO|DEBUG|TRACE)\b',
    re.IGNORECASE
)


def colorize_line(line: str) -> str:
    """Apply color to a log line based on detected log level."""
    match = LEVEL_PATTERN.search(line)
    if not match:
        return line

    level = match.group(1).upper()
    color = COLORS.get(level)

    if color:
        return f"{color}{line.rstrip()}{RESET}"
    return line


def main():
    """Read stdin line by line and colorize output."""
    try:
        for line in sys.stdin:
            sys.stdout.write(colorize_line(line))
            sys.stdout.write("\n")
            sys.stdout.flush()
    except KeyboardInterrupt:
        pass
    except BrokenPipeError:
        # Handle pipe closed (e.g., | head)
        devnull = open("/dev/null", "w")
        devnull.close()


if __name__ == "__main__":
    main()
