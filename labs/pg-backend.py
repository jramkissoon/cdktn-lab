import cdktn
from cdktn_constructs import DockerProvider, DockerPostgres, KindClusterStack
from cdktn_constructs.resources.kind import KindClusterNode

def main():
    app = cdktn.App()

    # Shared configuration details
    db_name = "terraform_state"
    db_user = "postgres"
    db_pass = "postgrespassword"
    db_port = 5432
    db_host = "127.0.0.1"

    # Stack 1: DB Bootstrap Stack (stores state locally)
    bootstrap_stack = cdktn.TerraformStack(app, "lab7-bootstrap-stack")
    
    docker_provider = DockerProvider(
        bootstrap_stack,
        "docker-provider",
        version="~> 3.0"
    )
    
    postgres = DockerPostgres(
        bootstrap_stack,
        "postgres",
        docker_provider=docker_provider,
        container_name="postgres-db",
        database_name=db_name,
        username=db_user,
        password=db_pass,
        external_port=db_port
    )

    # Output database connection info from Stack 1 for client verification
    cdktn.TerraformOutput(
        bootstrap_stack,
        "postgres_host",
        value=db_host,
        description="PostgreSQL Database Host"
    )
    cdktn.TerraformOutput(
        bootstrap_stack,
        "postgres_port",
        value=str(db_port),
        description="PostgreSQL Database Port"
    )
    cdktn.TerraformOutput(
        bootstrap_stack,
        "postgres_db",
        value=db_name,
        description="PostgreSQL Database Name"
    )

    # Stack 2: Kind Cluster Stack (stores state in the Postgres DB container from Stack 1)
    kind_stack = KindClusterStack(app, "lab7-kind-stack", name="pg-backend-node")
    
    # Construct PostgreSQL connection string
    conn_str = f"postgres://{db_user}:{db_pass}@{db_host}:{db_port}/{db_name}?sslmode=disable"
    
    # Synthesis-time validation of connection string format
    if not conn_str.startswith("postgres://") or "sslmode=" not in conn_str:
        raise ValueError(f"Invalid connection string format: {conn_str}")
        
    # Configure stack backend as PostgreSQL using the validated connection string
    cdktn.PgBackend(
        kind_stack,
        conn_str=conn_str
    )
    
    # Simple control-plane node for the Kind cluster
    control_plane = KindClusterNode(kind_stack, "control-plane", role="control-plane")
    kind_stack.cluster.resource.config.nodes = [control_plane]

    app.synth()
    print("✅ Postgres Backend stacks synthesis completed successfully!")

if __name__ == "__main__":
    main()
