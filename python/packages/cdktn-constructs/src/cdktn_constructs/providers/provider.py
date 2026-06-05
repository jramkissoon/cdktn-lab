from __future__ import annotations
import cdktn
from constructs import Construct
from typing import Any

class InfrastructureProvider(cdktn.TerraformProvider):
    """
    Base Terraform Provider for CDKTN infrastructure.
    """
    def __init__(
        self,
        scope: Construct,
        id: str,
        *,
        terraform_resource_type: str,
        terraform_provider_source: str,
        **kwargs: Any
    ):
        super().__init__(
            scope,
            id,
            terraform_resource_type=terraform_resource_type,
            terraform_provider_source=terraform_provider_source,
            **kwargs
        )
