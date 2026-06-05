import cdktn
from cdktn_constructs import DockerProvider, DockerOllama

def main():
    app = cdktn.App()

    # Stack: Standalone Ollama Docker Stack (stores state locally)
    stack = cdktn.TerraformStack(app, "ollama-docker-stack")
    
    docker_provider = DockerProvider(
        stack,
        "docker-provider",
        version="~> 3.0"
    )
    
    ollama = DockerOllama(
        stack,
        "ollama",
        docker_provider=docker_provider,
        container_name="ollama-standalone",
        external_port=11435,
        model_name="gemma4:e2b"
    )

    # Output Ollama host connection info for validation
    cdktn.TerraformOutput(
        stack,
        "ollama_host",
        value="http://127.0.0.1:11435",
        description="Ollama API Endpoint Host"
    )

    app.synth()
    print("✅ Standalone Ollama Docker stack synthesis completed successfully!")

if __name__ == "__main__":
    main()
