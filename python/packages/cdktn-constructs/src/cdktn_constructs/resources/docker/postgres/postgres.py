from __future__ import annotations
import cdktn
from constructs import Construct
from typing import Optional, Dict, Any, List
from cdktn_constructs.providers.docker.docker import DockerProvider
from cdktn_constructs.resources.docker.zot.zot import DockerImageResource, DockerContainerResource

class Postgres(Construct):
    """
    Out of cluster PostgreSQL database deployed as a Docker container.
    """
    def __init__(
        self,
        scope: Construct,
        id: str,
        *,
        docker_provider: Optional[DockerProvider] = None,
        container_name: Optional[str] = "postgres-db",
        image_name: Optional[str] = "postgres:16-alpine",
        database_name: str = "terraform_state",
        username: str = "postgres",
        password: str = "postgrespassword",
        external_port: int = 5432,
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
            name=image_name if image_name is not None else "postgres:16-alpine",
        )
        
        self.container = DockerContainerResource(
            self,
            "container",
            provider=self.provider,
            name=container_name if container_name is not None else "postgres-db",
            image_id=self.image.image_id_attribute,
            ports=[{
                "internal": 5432,
                "external": external_port,
            }],
            env=[
                f"POSTGRES_DB={database_name}",
                f"POSTGRES_USER={username}",
                f"POSTGRES_PASSWORD={password}",
            ]
        )
