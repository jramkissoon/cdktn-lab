package app

import (
	"encoding/json"
	"fmt"
	"os"
	"path/filepath"
)

type AppConfig struct {
	WorkspacePath string
	TofuPath      string
	Workspace     string
}

var Config AppConfig

// isNonLocalBackend parses cdk.tf.json to check if a backend other than "local" is defined
func isNonLocalBackend(workDir string) bool {
	jsonPath := filepath.Join(workDir, "cdk.tf.json")
	data, err := os.ReadFile(jsonPath)
	if err != nil {
		return false
	}
	var manifest struct {
		Terraform struct {
			Backend map[string]interface{} `json:"backend"`
		} `json:"terraform"`
	}
	if err := json.Unmarshal(data, &manifest); err != nil {
		return false
	}
	if len(manifest.Terraform.Backend) > 0 {
		if _, isLocal := manifest.Terraform.Backend["local"]; !isLocal {
			return true
		}
	}
	return false
}

// ResolvePaths returns the stack's working directory and the backend config path option
func (c *AppConfig) ResolvePaths(stackName string) (workDir string, backendOpt string, err error) {
	absWorkspacePath, err := filepath.Abs(c.WorkspacePath)
	if err != nil {
		return "", "", fmt.Errorf("failed to resolve absolute workspace path: %w", err)
	}

	// 1. Always look for stacks/ inside the workspace path
	stacksDir := filepath.Join(absWorkspacePath, "stacks")
	if _, statErr := os.Stat(stacksDir); statErr == nil {
		workDir = filepath.Join(stacksDir, stackName)
	} else {
		workDir = filepath.Join(absWorkspacePath, stackName)
	}

	// 2. If it is a non-local backend, we skip creating .tofustate/ and setting the local path option
	if isNonLocalBackend(workDir) {
		return workDir, "", nil
	}

	// 3. Create the local backend called .tofustate/ under workspace path
	tofuStateDir := filepath.Join(absWorkspacePath, ".tofustate")
	if err := os.MkdirAll(tofuStateDir, 0755); err != nil {
		return "", "", fmt.Errorf("failed to create .tofustate directory: %w", err)
	}

	// Determine backend state file name
	var stateFileName string
	if c.Workspace != "" {
		stateFileName = fmt.Sprintf("terraform.%s.%s.tfstate", stackName, c.Workspace)
	} else {
		stateFileName = fmt.Sprintf("terraform.%s.tfstate", stackName)
	}

	// Absolute path to the state file
	absStatePath := filepath.Join(tofuStateDir, stateFileName)

	// Get absolute path of the working directory
	absWorkDir, err := filepath.Abs(workDir)
	if err != nil {
		return "", "", fmt.Errorf("failed to resolve absolute working directory: %w", err)
	}

	// Calculate the relative path from workDir to absStatePath
	relStatePath, err := filepath.Rel(absWorkDir, absStatePath)
	if err != nil {
		return "", "", fmt.Errorf("failed to calculate relative state path: %w", err)
	}

	backendOpt = fmt.Sprintf("path=%s", relStatePath)
	return workDir, backendOpt, nil
}

func (c *AppConfig) GetTofuPath() string {
	return c.TofuPath
}

func (c *AppConfig) GetWorkspace() string {
	return c.Workspace
}
