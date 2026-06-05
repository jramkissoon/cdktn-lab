from __future__ import annotations
import cdktn
from constructs import Construct
from typing import Any

class InfrastructureResource(cdktn.TerraformResource):
    """
    Base Terraform Resource for CDKTN infrastructure.
    """
    def __init__(
        self,
        scope: Construct,
        id: str,
        *,
        terraform_resource_type: str,
        provider: cdktn.TerraformProvider,
        **kwargs: Any
    ):
        super().__init__(
            scope,
            id,
            terraform_resource_type=terraform_resource_type,
            provider=provider,
            **kwargs
        )
