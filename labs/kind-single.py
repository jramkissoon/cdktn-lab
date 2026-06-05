import cdktn
from cdktn_constructs import KindClusterStack
from cdktn_constructs.resources.kind import KindClusterNode

def main():
    app = cdktn.App()
    stack = KindClusterStack(app, "kind-single-stack", name="kind-single-node")
    
    # Define a single control-plane node
    control_plane = KindClusterNode(stack, "control-plane", role="control-plane")
    stack.cluster.resource.config.nodes = [control_plane]
    
    app.synth()
    print("✅ Single-node Kind cluster synthesis completed successfully!")

if __name__ == "__main__":
    main()
