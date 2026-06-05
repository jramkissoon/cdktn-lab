from __future__ import annotations
import cdktn
from constructs import Construct
from typing import Optional, List, Dict, Any, TYPE_CHECKING
from cdktn_constructs.providers.cluster.kind.kind import KindProvider
from cdktn_constructs.resources.resource import InfrastructureResource

if TYPE_CHECKING:
    from .node import KindClusterNode


class KindClusterResource(InfrastructureResource):
    """
    Low-level Terraform resource mapping to kind_cluster, requiring KindClusterProps.
    """
    def __init__(
        self,
        scope: Construct,
        id: str,
        *,
        config: KindClusterProps,
        provider: cdktn.TerraformProvider,
    ):
        super().__init__(
            scope,
            id,
            terraform_resource_type="kind_cluster",
            provider=provider,
        )
        self.config = config

    def _synthesize_attributes(self) -> Dict[str, Any]:
        cluster_name = self.config.name if self.config.name is not None else f"kind-{self.node.id}"
        attrs: Dict[str, Any] = {
            "name": cluster_name,
        }
        if self.config.node_image is not None:
            attrs["node_image"] = self.config.node_image
        if self.config.kubeconfig_path is not None:
            attrs["kubeconfig_path"] = self.config.kubeconfig_path
        if self.config.wait_for_ready is not None:
            attrs["wait_for_ready"] = self.config.wait_for_ready

        # Construct kind_config block if defined
        if self.config.kind_config is not None or self.config.nodes is not None:
            config_block: Dict[str, Any] = {
                "api_version": "kind.x-k8s.io/v1alpha4",
                "kind": "Cluster",
            }
            if self.config.kind_config is not None:
                config_block.update(self.config.kind_config)
            if self.config.nodes is not None:
                config_block["node"] = [node.to_dict() for node in self.config.nodes]
            attrs["kind_config"] = config_block

        return attrs

    @property
    def name_attribute(self) -> str:
        return self.get_string_attribute("name")

    @property
    def kubeconfig_path_attribute(self) -> str:
        return self.get_string_attribute("kubeconfig_path")

class KindClusterProps:
    """
    Property bag for KindCluster.
    """
    def __init__(
        self,
        *,
        name: Optional[str] = None,
        provider_version: Optional[str] = "~> 0.11.0",
        node_image: Optional[str] = None,
        kubeconfig_path: Optional[str] = None,
        wait_for_ready: Optional[bool] = None,
        kind_config: Optional[Dict[str, Any]] = None,
        nodes: Optional[List[KindClusterNode]] = None,
    ):
        self.name = name
        self.provider_version = provider_version
        self.node_image = node_image
        self.kubeconfig_path = kubeconfig_path
        self.wait_for_ready = wait_for_ready
        self.kind_config = kind_config
        self.nodes = nodes
