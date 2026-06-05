from __future__ import annotations
import cdktn
from constructs import Construct
from typing import Optional, List, Dict, Any
from cdktn_constructs.providers.cluster.kind.kind import KindProvider
from .resource import KindClusterResource, KindClusterProps
from .node import KindClusterNode

class KindCluster(Construct):
    """
    High-level Construct representing a Kind Cluster.
    Exposes only name and nodes in its public constructor.
    """
    def __init__(
        self,
        scope: Construct,
        id: str,
        *,
        name: Optional[str] = None,
        nodes: Optional[List[KindClusterNode]] = None,
    ):
        super().__init__(scope, id)
        
        # Build the configuration internally
        config = KindClusterProps(
            name=name,
            nodes=nodes,
        )
        
        # Automatically build provider and resource nested under self
        self.provider = KindProvider(self, "provider", version=config.provider_version)
        self.resource = KindClusterResource(self, "resource", config=config, provider=self.provider)

    @property
    def name(self) -> str:
        return self.resource.config.name if self.resource.config.name is not None else f"kind-{self.node.id}"

    @property
    def nodes(self) -> Optional[List[KindClusterNode]]:
        return self.resource.config.nodes

    def configure_local_registry(self, name: str, port: int) -> None:
        """Configures the Kind cluster to use a local registry via containerd_config_patches."""
        if self.resource.config.kind_config is None:
            self.resource.config.kind_config = {}
        kind_config = self.resource.config.kind_config
        if "containerd_config_patches" not in kind_config:
            kind_config["containerd_config_patches"] = []
        
        patch_content = f"""[plugins."io.containerd.grpc.v1.cri".registry.mirrors."localhost:{port}"]
  endpoint = ["http://{name}:{port}"]"""
        kind_config["containerd_config_patches"].append(patch_content)

    def disable_default_cni(self) -> None:
        """Disables the default CNI in the Kind cluster configuration."""
        if self.resource.config.kind_config is None:
            self.resource.config.kind_config = {}
        kind_config = self.resource.config.kind_config
        if "networking" not in kind_config:
            kind_config["networking"] = {}
        kind_config["networking"]["disable_default_cni"] = True
