# Go — Arize AX Experiments

OpenTelemetry / OpenInference tracing experiments for the Anthropic Go SDK, exportable to [Arize AX](https://arize.com) or a self-hosted [Phoenix](https://github.com/Arize-ai/phoenix) instance.

## Experiments

| Directory | Description |
|---|---|
| [`ex0/`](ex0/) | Auto-instrumentation via `anthropicotel` middleware — zero manual span code |

## Quick start

Each experiment is a standalone Go module. Enter the directory and run:

```sh
# Arize AX
ARIZE_SPACE_ID=<space-id> ARIZE_API_KEY=<api-key> ANTHROPIC_API_KEY=<key> \
  go run . -backend=ax

# Local Phoenix (default localhost:6006)
ANTHROPIC_API_KEY=<key> go run .
```

See each experiment's own README for full details.
