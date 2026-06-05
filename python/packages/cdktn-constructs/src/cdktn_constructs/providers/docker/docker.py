from __future__ import annotations
import cdktn
from constructs import Construct
from typing import Optional, Dict, Any
from cdktn_constructs.providers.provider import InfrastructureProvider

class DockerProvider(InfrastructureProvider):
    """
    Docker provider configuration.
    """
    def __init__(
        self,
        scope: Construct,
        id: str,
        *,
        host: Optional[str] = None,
        version: Optional[str] = None,
        alias: Optional[str] = None,
    ):
        super().__init__(
            scope,
            id,
            terraform_resource_type="docker",
            terraform_provider_source="kreuzwerker/docker",
        )
        self.host = host
        self.version = version
        self.alias = alias

    def to_terraform(self) -> Dict[str, Any]:
        res = super().to_terraform()
        if self.version and "terraform" in res and "required_providers" in res["terraform"]:
            prov_dict = res["terraform"]["required_providers"].get("docker", {})
            prov_dict["version"] = self.version
            res["terraform"]["required_providers"]["docker"] = prov_dict
        return res

    def _synthesize_attributes(self) -> Dict[str, Any]:
        attrs: Dict[str, Any] = {}
        if self.host is not None:
            attrs["host"] = self.host
        if self.alias is not None:
            attrs["alias"] = self.alias
        return attrs
