from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.semconv.attributes import service_attributes
from opentelemetry.trace import set_tracer_provider
from pydantic_settings import BaseSettings


class TelemetrySampleSettings(BaseSettings):
    otlp_endpoint: str | None = None

# Configure OpenTelemetry tracing to capture telemetry spans for visualization.
# This sets up the tracer provider with appropriate exporters.

# Load telemetry settings
settings = TelemetrySampleSettings()

# Create a resource to represent the service/sample
resource = Resource.create({
    service_attributes.SERVICE_NAME: "StudentTeacherWorkflow"
})

# Configure exporters
if settings.otlp_endpoint and OTLPSpanExporter:
    exporter = OTLPSpanExporter(endpoint=settings.otlp_endpoint)
    tracer_provider = TracerProvider(resource=resource)
    tracer_provider.add_span_processor(BatchSpanProcessor(exporter))
    set_tracer_provider(tracer_provider)
    print("OpenTelemetry tracing configured successfully!")
