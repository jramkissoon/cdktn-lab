from __future__ import annotations
import cdktn
from constructs import Construct
from typing import Optional, Dict, Any
from cdktn_constructs.providers.provider import InfrastructureProvider

class HelmProvider(InfrastructureProvider):
    """
    Helm provider configuration.
    """
    def __init__(
        self,
        scope: Construct,
        id: str,
        *,
        kubernetes: Optional[Dict[str, Any]] = None,
        version: Optional[str] = None,
        alias: Optional[str] = None,
    ):
        super().__init__(
            scope,
            id,
            terraform_resource_type="helm",
            terraform_provider_source="hashicorp/helm",
        )
        self.kubernetes = kubernetes
        self.version = version
        self.alias = alias

    def to_terraform(self) -> Dict[str, Any]:
        res = super().to_terraform()
        if self.version and "terraform" in res and "required_providers" in res["terraform"]:
            prov_dict = res["terraform"]["required_providers"].get("helm", {})
            prov_dict["version"] = self.version
            res["terraform"]["required_providers"]["helm"] = prov_dict
        return res

    def _synthesize_attributes(self) -> Dict[str, Any]:
        attrs: Dict[str, Any] = {}
        if self.kubernetes is not None:
            attrs["kubernetes"] = self.kubernetes
        if self.alias is not None:
            attrs["alias"] = self.alias
        return attrs
