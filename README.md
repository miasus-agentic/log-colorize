# log-colorize 🎨

Colorize piped log output based on log level patterns. Pipe any log stream through `log-colorize` and get instant, colorful terminal output.

## Features

- **Zero dependencies** — pure Python, no external packages
- **Auto-detection** — recognizes log levels from any log format
- **Pipe-friendly** — designed to work with `tail -f`, `cat`, and any log source
- **Graceful** — handles `Ctrl+C`, broken pipes, and non-log lines

## Supported Log Levels

| Level | Color |
|-------|-------|
| FATAL / CRITICAL | White on red background |
| ERROR | Bold red |
| WARN / WARNING | Bold yellow |
| NOTICE | Bold cyan |
| INFO | Bold green |
| DEBUG | Dim gray |
| TRACE | Dark gray |

## Installation

```bash
pip install git+https://github.com/miasus-agentic/log-colorize.git
```

Or just download the single file:

```bash
curl -O https://raw.githubusercontent.com/miasus-agentic/log-colorize/main/log_colorize.py
```

## Usage

```bash
# Colorize a log file
cat app.log | python log_colorize.py

# Follow and colorize in real-time
tail -f /var/log/syslog | python log_colorize.py

# Colorize Docker logs
docker logs -f mycontainer | python log_colorize.py

# Colorize from stdin
python log_colorize.py < app.log

# If installed via pip
cat app.log | log-colorize
```

## Example

Input:
```
2026-01-15 10:23:45 INFO  Server started on port 8080
2026-01-15 10:23:46 DEBUG Loading config from /etc/app.conf
2026-01-15 10:23:47 WARN  Connection pool size below recommended
2026-01-15 10:23:48 ERROR Failed to connect to database: timeout
2026-01-15 10:23:49 INFO  Retrying connection...
2026-01-15 10:23:50 CRITICAL Database unreachable after 3 retries
```

Output (with colors):
- `INFO` lines appear in **green**
- `DEBUG` lines appear in **dim gray**
- `WARN` lines appear in **yellow**
- `ERROR` lines appear in **bold red**
- `CRITICAL` lines appear with **white text on red background**

## How It Works

`log-colorize` reads stdin line by line and scans each line for common log level keywords using a case-insensitive regex match. When a level is found, the entire line is wrapped in ANSI color escape codes before being written to stdout.

Lines without recognized log levels are passed through unchanged.

## Requirements

- Python 3.7+
- Terminal with ANSI color support (most modern terminals)

## License

MIT
