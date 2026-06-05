# CDKTN Lab Architecture and Lab Reference

This document provides a high-level architectural overview of the CDKTerrain/OpenTofu (CDKTN) framework and categorizes the lab scenarios.

---

## Architecture Overview

### Core Components

1. **`tofuexec` CLI Wrapper (`/go/tofuexec`)**:
   - A Go-based CLI built on Cobra.
   - Manages relative backend state locations (`.tofustate/`) and runs OpenTofu initialization, planning, applying, and destruction.
   - Dynamically bypasses local path flags when non-local backend state providers (e.g. PostgreSQL) are declared.

2. **`cdktn-constructs` Library (`/python/packages/cdktn-constructs`)**:
   - The core CDKTF constructs library.
   - Defines reusable classes for `KindCluster`, shared `HelmProvider` deployments, and `Docker` containers.

---

## Lab Categories

The test lab scenarios are organized into three primary categories based on topology and backend configuration.

### Category 1: Local Kubernetes (Kind) Clusters

These labs focus on provisioning local Kubernetes instances using the Kind provider.

- **Lab 1 (Single Node)**: Synthesizes and plans a single control-plane Kind cluster.
- **Lab 2 (Multi-Stack)**: Manages two independent Kind cluster stacks concurrently.
- **Lab 3 (Custom Config)**: provisions a Kind cluster stack with custom node name allocations.
- **Lab 4 (Multi-Node Topology)**: Deploys a Kind cluster structured with dedicated control-plane and worker node groups.

### Category 2: Service Integrations (Docker & Helm)

These labs deploy foundational ecosystem services on top of Docker and Kubernetes.

- **Lab 5 (CI Lab - Docker)**: Deploys standalone Docker containers running `Gitea` (with automated admin credential seeding) and a minimal `Zot` image registry.
- **Lab 6 (KCM Lab - Helm)**: Provisions a Kind cluster, installs `Cert-Manager` (handling local CRDs), and deploys the `K0rdent KCM` controller stack via Helm.
- **Standalone Ollama**: Provisions a standalone `Ollama` container, mapping local host port `11435`, and automatically pre-loads the `gemma4:e2b` model on startup.

### Category 3: Bootstrapped State Backends

These labs verify database-driven infrastructure state tracking.

- **Lab 7 (PostgreSQL State Backend)**: A two-stack orchestration scenario:
  - Stack 1 (`lab7-bootstrap-stack`): Provisions a Docker-based PostgreSQL database.
  - Stack 2 (`lab7-kind-stack`): Provisions a Kind cluster, registering the running database as its OpenTofu state tracking backend (`PgBackend`).
