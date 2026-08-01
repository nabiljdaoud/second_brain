# secondbrain

## Installation

Clone the repo and install dependencies:

```bash
git clone <repo-url>
cd secondbrain
uv sync
```

## Usage

Via the CLI entrypoint:

```bash
uv run secondbrain
```

With the dev environment loaded:

```bash
uv run --env-file .env secondbrain
```

Via the Python module:

```bash
uv run python -m secondbrain
```

## Environment Variables

`.env.example` is the template for local configuration — copy it to `.env` for development:

```bash
cp .env.example .env
```

| Variable    | Default    | Description                                              |
|-------------|------------|-----------------------------------------------------------|
| `LOG_LEVEL` | `INFO`     | Console log level. Set to `DEBUG` in `.env` for verbose output. |
| `LOG_FILE`  | `app.log`  | Path to the log file.                                     |

`uv run --env-file .env` loads the dev environment explicitly — it is not loaded automatically.

## Logging

Every log line uses the same four fields, separated by ` | `:

```
<time> | <level> | <module>:<function>:<line> | <message>
```

For example:

```
2026-08-01 11:26:35 | INF | secondbrain.app:main:29 | Hello from secondbrain!
```

Timestamps are second-resolution (no milliseconds) and levels are abbreviated to a
fixed three characters, so the fields line up across lines:

| Level      | Code  |
|------------|-------|
| `TRACE`    | `TRC` |
| `DEBUG`    | `DBG` |
| `INFO`     | `INF` |
| `SUCCESS`  | `SUC` |
| `WARNING`  | `WRN` |
| `ERROR`    | `ERR` |
| `CRITICAL` | `CRT` |

Custom levels fall back to the first three characters of the level name.

The console output is colored; the log file is plain text.

## Testing

Run tests:

```bash
uv run pytest
```

Run tests with coverage:

```bash
uv run pytest --cov
```

## Documentation

Preview docs locally:

```bash
uv run python scripts/serve_docs.py
```

Build static docs:

```bash
uv run mkdocs build
```
