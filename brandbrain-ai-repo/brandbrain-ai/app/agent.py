"""Microsoft AI Foundry agent wrapper for BrandBrain AI."""

from pathlib import Path
from typing import Optional
from uuid import uuid4

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import FileSearchTool, PromptAgentDefinition
from azure.identity import DefaultAzureCredential

from app.config import (
    AGENT_NAME,
    FOUNDRY_PROJECT_ENDPOINT,
    MODEL_DEPLOYMENT_NAME,
    VECTOR_STORE_NAME,
    validate_config,
)
from app.prompts import BRANDBRAIN_SYSTEM_PROMPT


class BrandBrainAgent:
    """Creates a Foundry vector store, agent, and grounded responses."""

    def __init__(self) -> None:
        validate_config()

        self.project_client = AIProjectClient(
            endpoint=FOUNDRY_PROJECT_ENDPOINT,
            credential=DefaultAzureCredential(),
        )
        self.openai_client = self.project_client.get_openai_client()
        self.agent_name: Optional[str] = None
        self.agent_version: Optional[str] = None
        self.vector_store_id: Optional[str] = None

    def create_vector_store_with_file(self, file_path: str) -> str:
        """Create a Foundry vector store and upload one file for retrieval."""
        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        vector_store = self.openai_client.vector_stores.create(
            name=f"{VECTOR_STORE_NAME}-{uuid4().hex[:8]}"
        )

        with path.open("rb") as file_handle:
            self.openai_client.vector_stores.files.upload_and_poll(
                vector_store_id=vector_store.id,
                file=file_handle,
            )

        self.vector_store_id = vector_store.id
        return vector_store.id

    def create_agent(self, vector_store_id: str) -> dict:
        """Create a Foundry agent version with File Search enabled."""
        agent = self.project_client.agents.create_version(
            agent_name=AGENT_NAME,
            definition=PromptAgentDefinition(
                model=MODEL_DEPLOYMENT_NAME,
                instructions=BRANDBRAIN_SYSTEM_PROMPT,
                tools=[FileSearchTool(vector_store_ids=[vector_store_id])],
            ),
            description="RAG-powered brand content strategy agent.",
        )

        self.agent_name = agent.name
        self.agent_version = str(agent.version)

        return {
            "agent_name": agent.name,
            "agent_version": str(agent.version),
            "vector_store_id": vector_store_id,
        }

    def ask(self, question: str) -> str:
        """Ask the created Foundry agent a grounded question."""
        if not self.agent_name:
            self.agent_name = AGENT_NAME

        conversation = self.openai_client.conversations.create()

        response = self.openai_client.responses.create(
            conversation=conversation.id,
            input=question,
            extra_body={
                "agent_reference": {
                    "name": self.agent_name,
                    "type": "agent_reference",
                }
            },
        )

        return response.output_text

    def setup_from_file(self, file_path: str) -> dict:
        """Create vector store, upload file, and create the agent."""
        vector_store_id = self.create_vector_store_with_file(file_path)
        return self.create_agent(vector_store_id)
