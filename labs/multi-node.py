import cdktn
from cdktn_constructs import KindClusterStack, CertManager, HelmProvider, Kyverno, HelmZot
from cdktn_constructs.resources.kind import KindClusterNode

def main():
    app = cdktn.App()
    stack = KindClusterStack(app, "multi-node-stack", name="multi-node-cluster")
    
    # 1. Kind cluster configuration with 1 control plane and 1 worker node
    control_plane = KindClusterNode(stack, "control-plane", role="control-plane")
    worker = KindClusterNode(stack, "worker", role="worker")
    stack.cluster.resource.config.nodes = [control_plane, worker]
    
    # 2. Instantiate a shared HelmProvider for the stack using the cluster's dynamic kubeconfig path
    helm_provider = HelmProvider(
        stack,
        "shared-helm-provider",
        kubernetes={
            "config_path": stack.cluster.resource.kubeconfig_path_attribute
        }
    )
    
    # 3. Deploy CertManager using the shared Helm provider
    CertManager(
        stack,
        "cert-manager",
        helm_provider=helm_provider
    )
    
    # 4. Deploy Kyverno using the shared Helm provider
    Kyverno(
        stack,
        "kyverno",
        helm_provider=helm_provider
    )
    
    # 5. Deploy Zot registry using the shared Helm provider
    HelmZot(
        stack,
        "zot",
        helm_provider=helm_provider
    )
    
    app.synth()
    print("✅ Multi-node stack synthesis completed successfully!")

if __name__ == "__main__":
    main()
