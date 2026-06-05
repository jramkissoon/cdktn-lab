from __future__ import annotations
import cdktn
from constructs import Construct
from typing import Optional, Dict, Any, List
from cdktn_constructs.providers.docker.docker import DockerProvider
from cdktn_constructs.resources.docker.zot.zot import DockerImageResource, DockerContainerResource

class Gitea(Construct):
    """
    Out of cluster Gitea Git service deployed as a Docker container.
    """
    def __init__(
        self,
        scope: Construct,
        id: str,
        *,
        docker_provider: Optional[DockerProvider] = None,
        container_name: Optional[str] = "gitea",
        image_name: Optional[str] = "gitea/gitea:latest",
        external_port: int = 3000,
        ssh_port: int = 2222,
        admin_username: Optional[str] = "admin",
        admin_password: Optional[str] = "adminpassword",
        admin_email: Optional[str] = "admin@example.com",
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
            name=image_name if image_name is not None else "gitea/gitea:latest",
        )

        # Wrapper command to automatically initialize the admin user on startup
        command = [
            "/bin/sh", "-c",
            "/usr/bin/entrypoint & "
            "PID=$!; "
            "sleep 5; "  # Wait briefly for Gitea daemon to boot up
            f"su git -c \"gitea admin user create --username '{admin_username}' --password '{admin_password}' --email '{admin_email}' --admin --must-change-password=false\" || true; "
            "wait $PID"
        ]

        self.container = DockerContainerResource(
            self,
            "container",
            provider=self.provider,
            name=container_name if container_name is not None else "gitea",
            image_id=self.image.image_id_attribute,
            ports=[
                {
                    "internal": 3000,
                    "external": external_port,
                },
                {
                    "internal": 22,
                    "external": ssh_port,
                }
            ],
            command=command,
            env=["GITEA__security__INSTALL_LOCK=true"]
        )
