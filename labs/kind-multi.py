import cdktn
from cdktn_constructs import KindClusterStack
from cdktn_constructs.resources.kind import KindClusterNode

def main():
    app = cdktn.App()
    stack = KindClusterStack(app, "kind-multi-stack", name="kind-multi-node")
    
    control_plane = KindClusterNode(stack, "control-plane", role="control-plane")
    worker1 = KindClusterNode(stack, "worker-1", role="worker")
    worker2 = KindClusterNode(stack, "worker-2", role="worker")
    stack.cluster.resource.config.nodes = [control_plane, worker1, worker2]
    
    app.synth()
    print("✅ Multi-node Kind cluster synthesis completed successfully!")

if __name__ == "__main__":
    main()
