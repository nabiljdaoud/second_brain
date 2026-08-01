# Usage

## Installation

Clone the repository and install dependencies:

```bash
uv sync
```

## Running

Via the CLI entrypoint:

```bash
uv run secondbrain                          # production defaults
uv run --env-file .env secondbrain          # dev settings
```

Or as a Python module:

```bash
uv run python -m secondbrain
```

## Environment Variables

| Variable    | Default    | Description                          |
|-------------|------------|---------------------------------------|
| `LOG_LEVEL` | `INFO`     | Console log level (DEBUG, INFO, …)   |
| `LOG_FILE`  | `app.log`  | Path to the log file                 |

Copy `.env.example` to `.env` for development defaults, then run with `uv run --env-file .env`.

## Log format

Every log line is four ` | `-separated fields:

```
<time> | <level> | <module>:<function>:<line> | <message>
```

```
2026-08-01 11:26:35 | INF | secondbrain.app:main:29 | Hello from secondbrain!
```

Timestamps have second resolution — no milliseconds — and each level is abbreviated
to a fixed three-character code so the columns align:

| Level      | Code  |
|------------|-------|
| `TRACE`    | `TRC` |
| `DEBUG`    | `DBG` |
| `INFO`     | `INF` |
| `SUCCESS`  | `SUC` |
| `WARNING`  | `WRN` |
| `ERROR`    | `ERR` |
| `CRITICAL` | `CRT` |

Levels outside this table fall back to the first three characters of the level name.

!!! note

    The console output is colored — the timestamp green, the level and message tinted
    per severity, the source location cyan. The log file gets the identical format
    with the color markup stripped, so `app.log` stays plain text.

Both sinks share a single template, built by
[`log_format`](api.md#secondbrain.app.log_format).
