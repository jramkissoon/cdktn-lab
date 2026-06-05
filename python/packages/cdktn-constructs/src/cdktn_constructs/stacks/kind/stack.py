import cdktn
from constructs import Construct
from typing import Optional, List, Any
from cdktn_constructs.stacks.stack import InfrastructureStack
from cdktn_constructs.resources.kind import KindCluster, KindClusterNode

class KindClusterStack(InfrastructureStack):
    """
    A self-contained cdktn.TerraformStack containing a KindCluster.
    """
    def __init__(
        self,
        scope: Construct,
        id: str,
        *,
        stack_name: Optional[str] = None,
        name: Optional[str] = None,
        nodes: Optional[List[KindClusterNode]] = None,
        **kwargs: Any
    ):
        super().__init__(scope, id, stack_name=stack_name, **kwargs)
        
        # Pass the TerraformVariable name input value (or self.stack_name_input.value) to KindCluster
        self.cluster = KindCluster(
            self,
            "cluster",
            name=name if name is not None else self.stack_name_input.value,
            nodes=nodes
        )
