import os
import base64
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field, computed_field, SecretStr


from lib_oriv_tools.types.enums import EnvironmentEnum

MODEL_CONFIG = SettingsConfigDict(
    env_file=".env" if os.getenv("GITHUB_ACTIONS") != "true" else None,
    env_file_encoding="utf-8",
    extra="ignore",
)


class SecretSettings(BaseSettings):
    """
    Configuration settings for external API keys and secrets.
    """

    model_config = MODEL_CONFIG

    openai_api_key: SecretStr = Field(..., description="API key for OpenAI.")
    langfuse_secret_key: str = Field(
        ..., description="Secret key for Langfuse tracing."
    )
    langfuse_public_key: str = Field(
        ..., description="Public key for langfuse tracing."
    )

    @computed_field
    @property
    def otel_exporter_oltp_headers(self) -> str:
        langfuse_auth = base64.b64encode(
            f"{self.langfuse_public_key}:{self.langfuse_secret_key}".encode()
        ).decode()
        return f"Authorization=Basic {langfuse_auth}"


class URLSettings(BaseSettings):
    """
    Settings model to store various service endpoint URLs.
    """

    model_config = MODEL_CONFIG

    # nats_url: str = Field(..., description="URL of the NATS messaging service.")
    langfuse_host: str = Field(..., description="URL of the hosted Langfuse tracing.")

    @computed_field
    @property
    def otel_exporter_oltp_endpoint(self) -> str:
        return f"{self.langfuse_host}/api/public/otel"

    @computed_field
    @property
    def langfuse_prompt_host(self) -> str:
        return f"{self.langfuse_host}/api/public/v2/prompts"


class ProjectConfig(BaseSettings):
    """
    General project configuration settings.
    """

    model_config = MODEL_CONFIG

    environment: EnvironmentEnum = Field(
        EnvironmentEnum.PRODUCTION,
        description="The environment in which the application is running.",
    )
    port: int = Field(
        3700, description="The port number is which the application is running."
    )
    project_name: str = Field(
        "Chunking", description="The name of the working project."
    )
    ack_wait_time: int = Field(
        300,
        description="Duration (in seconds) JetStream waits for the message to be acknowledged before considering it unprocessed and redelivering it.",
    )


class Settings(BaseSettings):
    """
    Root configuration container for the application.

    This class aggregates all configuration settings, including API keys and project-level configs.

    Attributes:
        secrets: API key and other secrets related configuration.
        url: URL and endpoint configuration for various service.
        config: General project configuration.
    """

    model_config = MODEL_CONFIG

    secret: SecretSettings = SecretSettings()  # type: ignore
    url: URLSettings = URLSettings()  # type: ignore
    config: ProjectConfig = ProjectConfig()  # type: ignore


settings = Settings()
