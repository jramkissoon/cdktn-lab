import cdktn
from cdktn_constructs import DockerZot, DockerGitea, DockerProvider

def main():
    app = cdktn.App()
    stack = cdktn.TerraformStack(app, "ci-lab-stack")
    
    # Define shared Docker Provider
    docker_provider = DockerProvider(stack, "docker-provider", version="~> 3.0")
    
    # Deploy out-of-cluster Zot registry
    DockerZot(
        stack,
        "zot-docker",
        docker_provider=docker_provider,
        container_name="zot-registry-out-of-cluster",
        external_port=5001
    )
    
    # Deploy out-of-cluster Gitea service
    DockerGitea(
        stack,
        "gitea-docker",
        docker_provider=docker_provider,
        container_name="gitea-out-of-cluster",
        external_port=3000,
        ssh_port=2222
    )
    
    app.synth()
    print("✅ CI stack synthesis completed successfully!")

if __name__ == "__main__":
    main()
