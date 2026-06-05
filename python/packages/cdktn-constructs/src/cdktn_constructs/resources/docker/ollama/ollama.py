from __future__ import annotations
import cdktn
from constructs import Construct
from typing import Optional, Dict, Any, List
from cdktn_constructs.providers.docker.docker import DockerProvider
from cdktn_constructs.resources.docker.zot.zot import DockerImageResource, DockerContainerResource

class Ollama(Construct):
    """
    Standalone Ollama container deployed via Docker provider, with Google Gemma 4 model pre-pulled.
    """
    def __init__(
        self,
        scope: Construct,
        id: str,
        *,
        docker_provider: Optional[DockerProvider] = None,
        container_name: Optional[str] = "ollama-standalone",
        image_name: Optional[str] = "ollama/ollama:latest",
        external_port: int = 11434,
        model_name: str = "gemma4:e2b",
        provider_version: Optional[str] = "~> 3.0",
    ):
        super().__init__(scope, id)

        if docker_provider is not None:
            self.provider = docker_provider
        else:
            self.provider = DockerProvider(
                self,
                "docker-provider",
                version=provider_version,
            )

        self.image = DockerImageResource(
            self,
            "image",
            provider=self.provider,
            name=image_name if image_name is not None else "ollama/ollama:latest",
        )

        # Command to run Ollama and pull the model
        command = [
            "sh",
            "-c",
            f"ollama serve & sleep 5 && ollama pull {model_name} && wait"
        ]

        self.container = DockerContainerResource(
            self,
            "container",
            provider=self.provider,
            name=container_name if container_name is not None else "ollama-standalone",
            image_id=self.image.image_id_attribute,
            ports=[{
                "internal": 11434,
                "external": external_port,
            }],
            command=command,
            entrypoint=[""],
        )
