#  Copyright 2026 jramkissoon
#
#  Licensed under the Apache License, Version 2.0 (the "License");
#  you may not use this file except in compliance with the License.
#  You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
#  Unless required by applicable law or agreed to in writing, software
#  distributed under the License is distributed on an "AS IS" BASIS,
#  WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
#  See the License for the specific language governing permissions and
#  limitations under the License.

# If you update this file, please follow
# https://suva.sh/posts/well-documented-makefiles

SHELL := /usr/bin/env bash

MAKEFLAGS += --warn-undefined-variables
MAKEFLAGS += --no-builtin-rules

.ONESHELL:
.SHELLFLAGS = -euo pipefail -c
.EXPORT_ALL_VARIABLES:

##@ General

.DEFAULT_GOAL := help

.PHONY: help
help:  ## Display this help menu
	@awk 'BEGIN {FS = ":.*##"; printf "\nUsage:\n  make \033[36m<target>\033[0m\n"} /^[a-zA-Z_0-9%\-]+:.*?##/ { printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2 } /^##@/ { printf "\n\033[1m%s\033[0m\n", substr($$0, 5) } ' $(MAKEFILE_LIST)

# ------------------------------------------------------------------------------
# Configuration
# ------------------------------------------------------------------------------

UNAME_S := $(shell uname -s)
UNAME_M := $(shell uname -m)

ifeq ($(UNAME_S),Darwin)
    GOOS ?= darwin
else
    GOOS ?= linux
endif

ifeq ($(UNAME_M),x86_64)
    GOARCH ?= amd64
else ifeq ($(UNAME_M),arm64)
    GOARCH ?= arm64
else
    GOARCH ?= amd64
endif

ROOT_DIR := $(shell dirname $(realpath $(firstword $(MAKEFILE_LIST))))
TOOLS_DIR := hack/tools
BIN_DIR := bin
TOOLS_BIN_DIR := $(abspath $(TOOLS_DIR)/$(BIN_DIR))

export PATH :=$(abspath $(TOOLS_BIN_DIR)):$(PATH)

# Workspace Dependencies
OPENTOFU_VER := 1.8.8
OPENTOFU_BIN := tofu
OPENTOFU := $(abspath $(TOOLS_BIN_DIR)/$(OPENTOFU_BIN)-$(OPENTOFU_VER))
OPENTOFU_URL := https://github.com/opentofu/opentofu/releases/download/v$(OPENTOFU_VER)/tofu_$(OPENTOFU_VER)_$(GOOS)_$(GOARCH).tar.gz

##@ Validations

.PHONY: check-docker
check-docker: ## Verify Docker is available
	@command -v docker >/dev/null 2>&1 || { echo "Error: Docker is required but not installed"; exit 1; }
	@docker info >/dev/null 2>&1 || { echo "Error: Docker daemon is not running"; exit 1; }

##@ Tool Installations

.PHONY: tofu
tofu: $(OPENTOFU) ## Download and install OpenTofu binary locally

$(OPENTOFU): 
	@echo "Downloading opentofu $(OPENTOFU_VER)..."
	@mkdir -p $(TOOLS_BIN_DIR)
	@rm -f $(OPENTOFU) $(TOOLS_BIN_DIR)/$(OPENTOFU_BIN)
	@curl -fsSL "$(OPENTOFU_URL)" | tar -xz -C $(TOOLS_BIN_DIR)
	@mv $(TOOLS_BIN_DIR)/tofu $(OPENTOFU)
	@ln -sf $(OPENTOFU_BIN)-$(OPENTOFU_VER) $(TOOLS_BIN_DIR)/$(OPENTOFU_BIN)
	@echo "✅ opentofu $(OPENTOFU_VER) downloaded successfully"

##@ Build

.PHONY: build-cli
build-cli: ## Build the Go tofuexec CLI binary
	cd go/tofuexec && $(MAKE) build

.PHONY: synth
synth: ## Synthesize all stack configurations
	cd labs && $(MAKE) synth

##@ Labs Execution

.PHONY: lab1 lab2 lab3 lab4 lab5 lab6 lab7
lab1: tofu build-cli ## Run Lab 1: Plan kind-single stack
	cd labs && $(MAKE) lab1

lab2: tofu build-cli ## Run Lab 2: Plan kind-multi stack
	cd labs && $(MAKE) lab2

lab3: tofu build-cli ## Run Lab 3: Plan kind-custom stack
	cd labs && $(MAKE) lab3

lab4: tofu build-cli ## Run Lab 4: Plan multi-node stack
	cd labs && $(MAKE) lab4

lab5: tofu build-cli check-docker ## Run Lab 5: Plan Docker CI stack (Gitea + Zot)
	cd labs && $(MAKE) lab5

lab6: tofu build-cli check-docker ## Run Lab 6: Plan KCM stack (Kind + CertManager + KCM)
	cd labs && $(MAKE) lab6

lab7: tofu build-cli check-docker ## Run Lab 7: Plan Postgres state backend bootstrap stack
	cd labs && $(MAKE) lab7

##@ Cleanup

.PHONY: clean-all
clean-all: ## Clean all built artifacts, binaries, and distributions
	cd go/tofuexec && $(MAKE) clean || true
	cd labs && $(MAKE) clean || true
	rm -rf $(TOOLS_BIN_DIR)
