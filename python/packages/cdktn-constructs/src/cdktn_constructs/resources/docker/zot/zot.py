from __future__ import annotations
import cdktn
from constructs import Construct
from typing import Optional, Dict, Any, List
from cdktn_constructs.providers.docker.docker import DockerProvider
from cdktn_constructs.resources.resource import InfrastructureResource

class DockerImageResource(InfrastructureResource):
    """
    Low-level Terraform resource mapping to docker_image.
    """
    def __init__(
        self,
        scope: Construct,
        id: str,
        *,
        provider: DockerProvider,
        name: str,
        keep_locally: bool = True,
    ):
        super().__init__(
            scope,
            id,
            terraform_resource_type="docker_image",
            provider=provider,
        )
        self.image_name = name
        self.keep_locally = keep_locally

    def _synthesize_attributes(self) -> Dict[str, Any]:
        return {
            "name": self.image_name,
            "keep_locally": self.keep_locally,
        }

    @property
    def image_id_attribute(self) -> str:
        return self.get_string_attribute("image_id")

class DockerContainerResource(InfrastructureResource):
    """
    Low-level Terraform resource mapping to docker_container.
    """
    def __init__(
        self,
        scope: Construct,
        id: str,
        *,
        provider: DockerProvider,
        name: str,
        image_id: str,
        ports: List[Dict[str, Any]],
        command: Optional[List[str]] = None,
        entrypoint: Optional[List[str]] = None,
        env: Optional[List[str]] = None,
    ):
        super().__init__(
            scope,
            id,
            terraform_resource_type="docker_container",
            provider=provider,
        )
        self.container_name = name
        self.image_id = image_id
        self.ports = ports
        self.command = command
        self.entrypoint = entrypoint
        self.env = env

    def _synthesize_attributes(self) -> Dict[str, Any]:
        attrs = {
            "name": self.container_name,
            "image": self.image_id,
            "ports": self.ports,
        }
        if self.command is not None:
            attrs["command"] = self.command
        if self.entrypoint is not None:
            attrs["entrypoint"] = self.entrypoint
        if self.env is not None:
            attrs["env"] = self.env
        return attrs


class Zot(Construct):
    """
    Out of cluster Zot Container Registry deployed as a Docker container.
    """
    def __init__(
        self,
        scope: Construct,
        id: str,
        *,
        docker_provider: Optional[DockerProvider] = None,
        container_name: Optional[str] = "zot-registry",
        image_name: Optional[str] = "ghcr.io/project-zot/zot-minimal:latest",
        external_port: int = 5000,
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
            name=image_name if image_name is not None else "ghcr.io/project-zot/zot-minimal:latest",
        )
        
        self.container = DockerContainerResource(
            self,
            "container",
            provider=self.provider,
            name=container_name if container_name is not None else "zot-registry",
            image_id=self.image.image_id_attribute,
            ports=[{
                "internal": 5000,
                "external": external_port,
            }]
        )
