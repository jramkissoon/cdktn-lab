from __future__ import annotations
import cdktn
from constructs import Construct
from typing import Optional, List, Any

class InfrastructureStack(cdktn.TerraformStack):
    """
    Base Terraform Stack for CDKTN infrastructure.
    """
    def __init__(
        self,
        scope: Construct,
        id: str,
        *,
        stack_name: Optional[str] = None,
        **kwargs: Any
    ):
        super().__init__(scope, id, **kwargs)
        
        # 1. At minimum, a Terraform input variable called "stack-name"
        self.stack_name_input = cdktn.TerraformVariable(
            self,
            "stack-name",
            type="string",
            description="The name of this infrastructure stack",
            default=stack_name if stack_name is not None else id
        )
        
        # 2. At minimum, a list of outputs containing at least one TerraformOutput
        self.stack_name_output = cdktn.TerraformOutput(
            self,
            "stack_name_out",
            value=self.stack_name_input.value,
            description="The name of the synthesized stack"
        )
        
        self.outputs: List[cdktn.TerraformOutput] = [self.stack_name_output]
