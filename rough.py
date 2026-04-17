# ------------------- Observability Setup -------------------
from langsmith.integrations.otel import OtelSpanProcessor
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.instrumentation.crewai import CrewAIInstrumentor
from opentelemetry.instrumentation.openai import OpenAIInstrumentor

# Always create a new TracerProvider (overwrites any proxy)
provider = TracerProvider()
trace.set_tracer_provider(provider)

# Add LangSmith span processor
provider.add_span_processor(OtelSpanProcessor())

# Instrument CrewAI and OpenAI
CrewAIInstrumentor().instrument(tracer_provider=provider)
OpenAIInstrumentor().instrument(tracer_provider=provider)

print("✅ Instrumentation enabled – traces will be sent to LangSmith.")