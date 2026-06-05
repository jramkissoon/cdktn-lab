from __future__ import annotations
import cdktn
from constructs import Construct
from typing import Optional, List, Dict, Any

class KindClusterNode(Construct):
    """
    A single node in a Kind cluster configuration block.
    """
    def __init__(
        self,
        scope: Construct,
        id: str,
        role: str,
        extra_port_mappings: Optional[List[Dict[str, Any]]] = None,
    ):
        super().__init__(scope, id)
        self.role = role
        self.extra_port_mappings = extra_port_mappings
        self._taints: List[Dict[str, str]] = []

    def to_dict(self) -> Dict[str, Any]:
        res: Dict[str, Any] = {"role": self.role}
        if self.extra_port_mappings is not None:
            res["extra_port_mappings"] = self.extra_port_mappings
            
        if self._taints:
            taint_strs = [f"{t['key']}={t['value']}:{t['effect']}" for t in self._taints]
            taint_arg = ",".join(taint_strs)
            config_kind = "InitConfiguration" if self.role == "control-plane" else "JoinConfiguration"
            patch = f"""kind: {config_kind}
nodeRegistration:
  kubeletExtraArgs:
    register-with-taints: "{taint_arg}"
"""
            res["kubeadm_config_patches"] = [patch]
            
        return res

    def add_taint(self, key: str, value: str, effect: str) -> None:
        """Adds a taint to this node (e.g. key=value:NoSchedule)."""
        self._taints.append({"key": key, "value": value, "effect": effect})

    def get_taints(self) -> List[Dict[str, str]]:
        """Returns the list of taints applied to this node."""
        return self._taints

    def add_extra_port_mapping(
        self,
        container_port: int,
        host_port: int,
        listen_address: Optional[str] = None,
        protocol: Optional[str] = None,
    ) -> None:
        """Adds an extra port mapping to this node."""
        if self.extra_port_mappings is None:
            self.extra_port_mappings = []
        
        mapping: Dict[str, Any] = {
            "container_port": container_port,
            "host_port": host_port,
        }
        if listen_address is not None:
            mapping["listen_address"] = listen_address
        if protocol is not None:
            mapping["protocol"] = protocol
            
        self.extra_port_mappings.append(mapping)
