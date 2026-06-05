package app

import (
	"os"
	"path/filepath"
	"testing"
)

func TestResolvePaths(t *testing.T) {
	tmpDir, err := os.MkdirTemp("", "tofuexec-test")
	if err != nil {
		t.Fatalf("failed to create temp dir: %v", err)
	}
	defer os.RemoveAll(tmpDir)

	cfg := &AppConfig{
		WorkspacePath: tmpDir,
		TofuPath:      "tofu-dummy",
		Workspace:     "dev",
	}

	workDir, backendOpt, err := cfg.ResolvePaths("teststack")
	if err != nil {
		t.Fatalf("ResolvePaths failed: %v", err)
	}

	expectedWorkDir := filepath.Join(tmpDir, "teststack")
	if workDir != expectedWorkDir {
		t.Errorf("expected workDir %s, got %s", expectedWorkDir, workDir)
	}

	expectedBackendOpt := "path=../.tofustate/terraform.teststack.dev.tfstate"
	if backendOpt != expectedBackendOpt {
		t.Errorf("expected backendOpt %s, got %s", expectedBackendOpt, backendOpt)
	}

	// Verify .tofustate folder exists
	tofuStateDir := filepath.Join(tmpDir, ".tofustate")
	if _, err := os.Stat(tofuStateDir); os.IsNotExist(err) {
		t.Errorf(".tofustate dir was not created")
	}
}
