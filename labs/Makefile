.PHONY: help clean build-cli \
        synth synth-single synth-multi synth-custom synth-multi-node synth-ci synth-kcm synth-pg-backend \
        init plan apply destroy \
        lab lab1 lab2 lab3 lab4 lab5 lab6 lab7 \
        deploy-lab1 deploy-lab2 deploy-lab3 deploy-lab4 deploy-lab5 deploy-lab6 deploy-lab7 \
        destroy-lab1 destroy-lab2 destroy-lab3 destroy-lab4 destroy-lab5 destroy-lab6 destroy-lab7

TOFUEXEC = ../go/tofuexec/bin/tofuexec

help: ## Display this help message
	@grep -E '^[a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-15s\033[0m %s\n", $$1, $$2}'

$(TOFUEXEC):
	cd ../go/tofuexec && $(MAKE) build

build-cli: $(TOFUEXEC) ## Build the tofuexec CLI binary

# Synthesis targets
synth-single: ## Synthesize kind-single stack config
	uv run --project ../python python kind-single.py

synth-multi: ## Synthesize kind-multi stack config
	uv run --project ../python python kind-multi.py

synth-custom: ## Synthesize kind-custom stack config
	uv run --project ../python python kind-custom.py

synth-multi-node: ## Synthesize multi-node stack config
	uv run --project ../python python multi-node.py

synth-ci: ## Synthesize ci stack config (Docker-based Gitea and Zot)
	uv run --project ../python python ci-lab.py

synth-kcm: ## Synthesize kcm stack config (Kind + CertManager + KCM)
	uv run --project ../python python kcm-lab.py

synth-pg-backend: ## Synthesize pg-backend stack config
	uv run --project ../python python pg-backend.py

synth-ollama-docker: ## Synthesize ollama-docker stack config
	uv run --project ../python python ollama-docker.py

synth: synth-single synth-multi synth-custom synth-multi-node synth-ci synth-kcm synth-pg-backend synth-ollama-docker ## Synthesize all stack configs

# CLI Execution targets
init: $(TOFUEXEC) synth ## Initialize all synthesized OpenTofu stacks
	$(TOFUEXEC) init kind-single-stack --workspace-path cdktf.out
	$(TOFUEXEC) init kind-multi-stack --workspace-path cdktf.out
	$(TOFUEXEC) init kind-custom-stack --workspace-path cdktf.out
	$(TOFUEXEC) init multi-node-stack --workspace-path cdktf.out
	$(TOFUEXEC) init ci-lab-stack --workspace-path cdktf.out
	$(TOFUEXEC) init kcm-lab-stack --workspace-path cdktf.out

plan: $(TOFUEXEC) ## Generate OpenTofu execution plan for all stacks
	$(TOFUEXEC) plan kind-single-stack --workspace-path cdktf.out
	$(TOFUEXEC) plan kind-multi-stack --workspace-path cdktf.out
	$(TOFUEXEC) plan kind-custom-stack --workspace-path cdktf.out
	$(TOFUEXEC) plan multi-node-stack --workspace-path cdktf.out
	$(TOFUEXEC) plan ci-lab-stack --workspace-path cdktf.out
	$(TOFUEXEC) plan kcm-lab-stack --workspace-path cdktf.out

apply: $(TOFUEXEC) ## Apply infrastructure changes for all stacks
	$(TOFUEXEC) apply kind-single-stack --workspace-path cdktf.out
	$(TOFUEXEC) apply kind-multi-stack --workspace-path cdktf.out
	$(TOFUEXEC) apply kind-custom-stack --workspace-path cdktf.out
	$(TOFUEXEC) apply multi-node-stack --workspace-path cdktf.out
	$(TOFUEXEC) apply ci-lab-stack --workspace-path cdktf.out
	$(TOFUEXEC) apply kcm-lab-stack --workspace-path cdktf.out

destroy: $(TOFUEXEC) ## Destroy OpenTofu-managed infrastructure for all stacks
	$(TOFUEXEC) destroy kind-single-stack --workspace-path cdktf.out
	$(TOFUEXEC) destroy kind-multi-stack --workspace-path cdktf.out
	$(TOFUEXEC) destroy kind-custom-stack --workspace-path cdktf.out
	$(TOFUEXEC) destroy multi-node-stack --workspace-path cdktf.out
	$(TOFUEXEC) destroy ci-lab-stack --workspace-path cdktf.out
	$(TOFUEXEC) destroy kcm-lab-stack --workspace-path cdktf.out

# Labs (Plan only)
lab1: $(TOFUEXEC) synth-single ## Lab 1: Synth, Init, and Plan kind-single stack
	$(TOFUEXEC) init kind-single-stack --workspace-path cdktf.out
	$(TOFUEXEC) plan kind-single-stack --workspace-path cdktf.out

lab2: $(TOFUEXEC) synth-multi ## Lab 2: Synth, Init, and Plan kind-multi stack
	$(TOFUEXEC) init kind-multi-stack --workspace-path cdktf.out
	$(TOFUEXEC) plan kind-multi-stack --workspace-path cdktf.out

lab3: $(TOFUEXEC) synth-custom ## Lab 3: Synth, Init, and Plan kind-custom stack
	$(TOFUEXEC) init kind-custom-stack --workspace-path cdktf.out
	$(TOFUEXEC) plan kind-custom-stack --workspace-path cdktf.out

lab4: $(TOFUEXEC) synth-multi-node ## Lab 4: Synth, Init, and Plan multi-node stack
	$(TOFUEXEC) init multi-node-stack --workspace-path cdktf.out
	$(TOFUEXEC) plan multi-node-stack --workspace-path cdktf.out

lab5: $(TOFUEXEC) synth-ci ## Lab 5: Synth, Init, and Plan ci stack (Docker Gitea + Zot)
	$(TOFUEXEC) init ci-lab-stack --workspace-path cdktf.out
	$(TOFUEXEC) plan ci-lab-stack --workspace-path cdktf.out

lab6: $(TOFUEXEC) synth-kcm ## Lab 6: Synth, Init, and Plan kcm stack (Kind + CertManager + KCM)
	$(TOFUEXEC) init kcm-lab-stack --workspace-path cdktf.out
	$(TOFUEXEC) plan kcm-lab-stack --workspace-path cdktf.out

lab7: $(TOFUEXEC) synth-pg-backend ## Lab 7: Synth, Init, and Plan lab7-bootstrap-stack (DB bootstrap)
	$(TOFUEXEC) init lab7-bootstrap-stack --workspace-path cdktf.out
	$(TOFUEXEC) plan lab7-bootstrap-stack --workspace-path cdktf.out

lab: lab1 lab2 lab3 lab4 lab5 lab6 lab7 ## Run all labs (Synth, Init, and Plan)

# Deploy Labs (Apply only)
deploy-lab1: $(TOFUEXEC) synth-single ## Deploy Lab 1: Synth, Init, and Apply kind-single stack
	$(TOFUEXEC) init kind-single-stack --workspace-path cdktf.out
	$(TOFUEXEC) apply kind-single-stack --workspace-path cdktf.out

deploy-lab2: $(TOFUEXEC) synth-multi ## Deploy Lab 2: Synth, Init, and Apply kind-multi stack
	$(TOFUEXEC) init kind-multi-stack --workspace-path cdktf.out
	$(TOFUEXEC) apply kind-multi-stack --workspace-path cdktf.out

deploy-lab3: $(TOFUEXEC) synth-custom ## Deploy Lab 3: Synth, Init, and Apply kind-custom stack
	$(TOFUEXEC) init kind-custom-stack --workspace-path cdktf.out
	$(TOFUEXEC) apply kind-custom-stack --workspace-path cdktf.out

deploy-lab4: $(TOFUEXEC) synth-multi-node ## Deploy Lab 4: Synth, Init, and Apply multi-node stack
	$(TOFUEXEC) init multi-node-stack --workspace-path cdktf.out
	$(TOFUEXEC) apply multi-node-stack --workspace-path cdktf.out

deploy-lab5: $(TOFUEXEC) synth-ci ## Deploy Lab 5: Synth, Init, and Apply ci stack
	$(TOFUEXEC) init ci-lab-stack --workspace-path cdktf.out
	$(TOFUEXEC) apply ci-lab-stack --workspace-path cdktf.out

deploy-lab6: $(TOFUEXEC) synth-kcm ## Deploy Lab 6: Synth, Init, and Apply kcm stack
	$(TOFUEXEC) init kcm-lab-stack --workspace-path cdktf.out
	$(TOFUEXEC) apply kcm-lab-stack --workspace-path cdktf.out

deploy-lab7: $(TOFUEXEC) synth-pg-backend ## Deploy Lab 7: Deploy lab7-bootstrap-stack, then Init and Deploy lab7-kind-stack
	$(TOFUEXEC) init lab7-bootstrap-stack --workspace-path cdktf.out
	$(TOFUEXEC) apply lab7-bootstrap-stack --workspace-path cdktf.out
	@echo "Waiting for PostgreSQL container to be ready..."
	@sleep 5
	$(TOFUEXEC) init lab7-kind-stack --workspace-path cdktf.out
	$(TOFUEXEC) apply lab7-kind-stack --workspace-path cdktf.out

# Destroy Labs
destroy-lab1: $(TOFUEXEC) ## Destroy Lab 1: Destroy kind-single stack resources
	$(TOFUEXEC) destroy kind-single-stack --workspace-path cdktf.out

destroy-lab2: $(TOFUEXEC) ## Destroy Lab 2: Destroy kind-multi stack resources
	$(TOFUEXEC) destroy kind-multi-stack --workspace-path cdktf.out

destroy-lab3: $(TOFUEXEC) ## Destroy Lab 3: Destroy kind-custom stack resources
	$(TOFUEXEC) destroy kind-custom-stack --workspace-path cdktf.out

destroy-lab4: $(TOFUEXEC) ## Destroy Lab 4: Destroy multi-node stack resources
	$(TOFUEXEC) destroy multi-node-stack --workspace-path cdktf.out

destroy-lab5: $(TOFUEXEC) ## Destroy Lab 5: Destroy ci stack resources
	$(TOFUEXEC) destroy ci-lab-stack --workspace-path cdktf.out

destroy-lab6: $(TOFUEXEC) ## Destroy Lab 6: Destroy kcm stack resources
	$(TOFUEXEC) destroy kcm-lab-stack --workspace-path cdktf.out

destroy-lab7: $(TOFUEXEC) ## Destroy Lab 7: Destroy lab7-kind-stack resources, then lab7-bootstrap-stack
	$(TOFUEXEC) destroy lab7-kind-stack --workspace-path cdktf.out
	$(TOFUEXEC) destroy lab7-bootstrap-stack --workspace-path cdktf.out

deploy-ollama-docker: $(TOFUEXEC) synth-ollama-docker ## Deploy Standalone Ollama Docker Container
	$(TOFUEXEC) init ollama-docker-stack --workspace-path cdktf.out
	$(TOFUEXEC) apply ollama-docker-stack --workspace-path cdktf.out

destroy-ollama-docker: $(TOFUEXEC) ## Destroy Standalone Ollama Docker Container
	$(TOFUEXEC) destroy ollama-docker-stack --workspace-path cdktf.out

clean: ## Clean generated build/synthesized artifacts and tofu states
	rm -rf cdktf.out .tofustate
