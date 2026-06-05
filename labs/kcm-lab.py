import cdktn
from cdktn_constructs import KindClusterStack, CertManager, HelmProvider, Kcm
from cdktn_constructs.resources.kind import KindClusterNode

def main():
    app = cdktn.App()
    stack = KindClusterStack(app, "kcm-lab-stack", name="kcm-lab-node")
    
    # 1. Define a single control-plane node for the Kind cluster
    control_plane = KindClusterNode(stack, "control-plane", role="control-plane")
    stack.cluster.resource.config.nodes = [control_plane]
    
    # 2. Instantiate a shared HelmProvider using the cluster's dynamic kubeconfig path
    helm_provider = HelmProvider(
        stack,
        "shared-helm-provider",
        kubernetes={
            "config_path": stack.cluster.resource.kubeconfig_path_attribute
        }
    )
    
    # 3. Deploy Cert-Manager (required by KCM webhook)
    cert_manager = CertManager(
        stack,
        "cert-manager",
        helm_provider=helm_provider
    )
    
    # 4. Deploy KCM (k0rdent Cluster Manager)
    kcm = Kcm(
        stack,
        "kcm",
        helm_provider=helm_provider,
        depends_on=[cert_manager.resource]
    )
    
    app.synth()
    print("✅ KCM stack synthesis completed successfully!")

if __name__ == "__main__":
    main()
