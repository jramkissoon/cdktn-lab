import cdktn
from cdktn_constructs import KindClusterStack
from cdktn_constructs.resources.kind import KindClusterNode

def main():
    app = cdktn.App()
    stack = KindClusterStack(app, "kind-custom-stack", name="kind-custom-node")
    
    # Configure custom registry and disable default CNI
    stack.cluster.configure_local_registry("combined-zot-registry", 5000)
    stack.cluster.disable_default_cni()
    
    control_plane = KindClusterNode(stack, "control-plane", role="control-plane")
    worker1 = KindClusterNode(stack, "worker-1", role="worker")
    
    # Configure taints and extra port mappings on the worker node
    worker1.add_taint(key="dedicated", value="builder", effect="NoSchedule")
    worker1.add_extra_port_mapping(container_port=80, host_port=80)
    
    stack.cluster.resource.config.nodes = [control_plane, worker1]
    
    app.synth()
    print("✅ Custom Kind cluster synthesis completed successfully!")

if __name__ == "__main__":
    main()
