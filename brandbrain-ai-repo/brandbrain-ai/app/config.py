"""Application configuration for BrandBrain AI."""

import os
from dotenv import load_dotenv

load_dotenv()

FOUNDRY_PROJECT_ENDPOINT = os.getenv("FOUNDRY_PROJECT_ENDPOINT")
MODEL_DEPLOYMENT_NAME = os.getenv("MODEL_DEPLOYMENT_NAME")
AGENT_NAME = os.getenv("AGENT_NAME", "brandbrain-ai-agent")
VECTOR_STORE_NAME = os.getenv("VECTOR_STORE_NAME", "brandbrain-vector-store")


def validate_config() -> None:
    """Validate required environment variables."""
    missing = []

    if not FOUNDRY_PROJECT_ENDPOINT:
        missing.append("FOUNDRY_PROJECT_ENDPOINT")

    if not MODEL_DEPLOYMENT_NAME:
        missing.append("MODEL_DEPLOYMENT_NAME")

    if missing:
        raise ValueError(
            "Missing required environment variables: " + ", ".join(missing)
        )
