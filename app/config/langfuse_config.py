import openlit
from langfuse import Langfuse

from lib_oriv_tools.types.enums import EnvironmentEnum

from app.config.app_config import settings


langfuse_client = Langfuse(
    secret_key=settings.secret.langfuse_secret_key,
    public_key=settings.secret.langfuse_public_key,
    host=settings.url.langfuse_host,
)

openlit.init(
    tracer=langfuse_client._otel_tracer,
    application_name=settings.config.project_name,
    otlp_headers=settings.secret.otel_exporter_oltp_headers,
    otlp_endpoint=settings.url.otel_exporter_oltp_endpoint,
    disable_batch=(
        True if settings.config.environment != EnvironmentEnum.PRODUCTION else False
    ),
)
