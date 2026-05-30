# ex0 — Anthropic SDK Auto-Instrumentation (Go)

Demonstrates zero-code-change OpenTelemetry tracing for the Anthropic Go SDK using the [OpenInference](https://github.com/Arize-ai/openinference) instrumentation middleware. Every `client.Messages.New` call automatically emits an LLM span with model, token counts, and prompt/completion content.

## How it works

```
client.Messages.New()
  → anthropicotel middleware
  → OpenInference LLM span
  → OTel TracerProvider (batch)
  → OTLP/HTTP exporter → Arize AX  (or local Phoenix)
```

The single wiring point is `option.WithMiddleware(anthropicotel.Middleware(...))` when constructing the Anthropic client — no manual span creation needed.

## Prerequisites

- Go 1.25+
- `ANTHROPIC_API_KEY` environment variable

## Run

### Arize AX backend

```sh
ARIZE_SPACE_ID=<your-space-id> \
ARIZE_API_KEY=<your-api-key> \
ANTHROPIC_API_KEY=<your-key> \
  go run . -backend=ax
```

Traces are exported to `otlp.arize.com` authenticated via `space_id` / `api_key` headers.

### Local Phoenix backend (default)

Start Phoenix first:

```sh
pip install arize-phoenix
phoenix serve          # listens on localhost:6006
```

Then run:

```sh
ANTHROPIC_API_KEY=<your-key> go run .
```

Or point at a non-default Phoenix host:

```sh
PHOENIX_ENDPOINT=myhost:6006 ANTHROPIC_API_KEY=<your-key> go run .
```

## Key dependencies

| Package | Role |
|---|---|
| `github.com/anthropics/anthropic-sdk-go` | Anthropic API client |
| `github.com/Arize-ai/openinference/go/openinference-instrumentation-anthropic-sdk-go` | Auto-instrumentation middleware |
| `go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp` | OTLP/HTTP span exporter |

## Files

| File | Description |
|---|---|
| `main.go` | Entry point — sets up the TracerProvider and runs one inference call |
| `docs/example.go` | Minimal usage snippet (global OTel tracer, no exporter setup) |
| `docs/example_arize.go` | Import-only snippet showing the middleware wiring |
