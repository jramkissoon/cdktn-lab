from __future__ import annotations
import json
import cdktn
from constructs import Construct
from typing import Optional, Dict, Any
from cdktn_constructs.providers.helm.helm import HelmProvider
from cdktn_constructs.resources.resource import InfrastructureResource

class KyvernoResource(InfrastructureResource):
    """
    Low-level Terraform resource mapping to helm_release for Kyverno.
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
    ):
        super().__init__(
            scope,
            id,
            terraform_resource_type="helm_release",
            provider=provider,
        )
        self.namespace = namespace
        self.version = version
        self.values = values

    def _synthesize_attributes(self) -> Dict[str, Any]:
        attrs = {
            "name": "kyverno",
            "repository": "https://kyverno.github.io/kyverno/",
            "chart": "kyverno",
            "namespace": self.namespace,
            "create_namespace": True,
            "version": self.version,
        }
        if self.values:
            attrs["values"] = [json.dumps(self.values)]
        return attrs

class Kyverno(Construct):
    """
    High-level Construct representing Kyverno policy engine deployed via Helm.
    """
    def __init__(
        self,
        scope: Construct,
        id: str,
        *,
        cluster_kubeconfig_path: Optional[str] = None,
        helm_provider: Optional[HelmProvider] = None,
        namespace: Optional[str] = "kyverno",
        version: Optional[str] = "3.8.1",
        values: Optional[Dict[str, Any]] = None,
        provider_version: Optional[str] = "~> 2.10.0",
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
        
        release_values = {}
        if values is not None:
            release_values.update(values)
            
        self.resource = KyvernoResource(
            self,
            "release",
            provider=self.provider,
            namespace=namespace if namespace is not None else "kyverno",
            version=version if version is not None else "3.8.1",
            values=release_values,
        )
