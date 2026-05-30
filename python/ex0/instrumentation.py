# instrumentation.py
import os

from arize.otel import register
from openinference.instrumentation.anthropic import AnthropicInstrumentor

tracer_provider = register(
    space_id=os.environ["ARIZE_SPACE_ID"],
    api_key=os.environ["ARIZE_API_KEY"],
    project_name=os.environ["ARIZE_PROJECT_NAME"],
)

AnthropicInstrumentor().instrument(tracer_provider=tracer_provider)
print("Arize AX tracing initialized for Anthropic.")
