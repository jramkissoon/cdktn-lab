from __future__ import annotations
import json
import cdktn
from constructs import Construct
from typing import Optional, Dict, Any, List
from cdktn_constructs.providers.helm.helm import HelmProvider
from cdktn_constructs.resources.resource import InfrastructureResource

class KcmResource(InfrastructureResource):
    """
    Low-level Terraform resource mapping to helm_release for k0rdent KCM.
    """
    def __init__(
        self,
        scope: Construct,
        id: str,
        *,
        provider: HelmProvider,
        namespace: str,
        version: str,
        values: Dict[str, Any],
        depends_on: Optional[List[Any]] = None,
    ):
        super().__init__(
            scope,
            id,
            terraform_resource_type="helm_release",
            provider=provider,
            depends_on=depends_on,
        )
        self.namespace = namespace
        self.version = version
        self.values = values

    def _synthesize_attributes(self) -> Dict[str, Any]:
        attrs = {
            "name": "kcm",
            "repository": "oci://ghcr.io/k0rdent/kcm/charts",
            "chart": "kcm",
            "namespace": self.namespace,
            "create_namespace": True,
            "version": self.version,
            "skip_crds": False,
        }
        if self.values:
            attrs["values"] = [json.dumps(self.values)]
        return attrs

class Kcm(Construct):
    """
    High-level Construct representing k0rdent Cluster Manager (KCM) deployed via Helm.
    """
    def __init__(
        self,
        scope: Construct,
        id: str,
        *,
        cluster_kubeconfig_path: Optional[str] = None,
        helm_provider: Optional[HelmProvider] = None,
        namespace: Optional[str] = "kcm-system",
        version: Optional[str] = "1.9.0",
        values: Optional[Dict[str, Any]] = None,
        provider_version: Optional[str] = "~> 2.10.0",
        depends_on: Optional[List[Any]] = None,
    ):
        super().__init__(scope, id)
        
        if helm_provider is not None:
            self.provider = helm_provider
        elif cluster_kubeconfig_path is not None:
            self.provider = HelmProvider(
                self,
                "helm-provider",
                version=provider_version,
                kubernetes={
                    "config_path": cluster_kubeconfig_path
                }
            )
        else:
            raise ValueError("Either cluster_kubeconfig_path or helm_provider must be provided")
            
        # Default values disabling templates, management/initial resources, and nested cert-manager
        release_values = {
            "controller": {
                "createTemplates": False,
                "createManagement": False
            },
            "regional": {
                "cert-manager": {
                    "enabled": False
                }
            }
        }
        
        if values is not None:
            if "controller" in values and isinstance(values["controller"], dict):
                release_values["controller"].update(values["controller"])
            if "regional" in values and isinstance(values["regional"], dict):
                if "cert-manager" in values["regional"] and isinstance(values["regional"]["cert-manager"], dict):
                    release_values["regional"]["cert-manager"].update(values["regional"]["cert-manager"])
                for rk, rv in values["regional"].items():
                    if rk != "cert-manager":
                        release_values["regional"][rk] = rv
            for k, v in values.items():
                if k not in ("controller", "regional"):
                    release_values[k] = v
            
        self.resource = KcmResource(
            self,
            "release",
            provider=self.provider,
            namespace=namespace if namespace is not None else "kcm-system",
            version=version if version is not None else "1.9.0",
            values=release_values,
            depends_on=depends_on,
        )
