package cli

import (
	"context"
	"fmt"

	"cdktn-lab/tofuexec/pkg/tofuexec"
	"github.com/kris-nova/logger"
	"github.com/spf13/cobra"
)

func NewInitCmd(cfg Config) *cobra.Command {
	return &cobra.Command{
		Use:   "init [stack-name]",
		Short: "Initialize OpenTofu working directory",
		Args:  cobra.ExactArgs(1),
		RunE: func(cmd *cobra.Command, args []string) error {
			stackName := args[0]
			workDir, backendOpt, err := cfg.ResolvePaths(stackName)
			if err != nil {
				return err
			}

			logger.Info("Found tofu binary: %s", cfg.GetTofuPath())
			logger.Info("Found working directory: %s", workDir)
			if cfg.GetWorkspace() != "" {
				logger.Info("Found workspace: %s", cfg.GetWorkspace())
			}
			logger.Info("Configuring backend state path relative options: %s", backendOpt)

			runner, err := tofuexec.NewRunner(workDir, cfg.GetTofuPath())
			if err != nil {
				return fmt.Errorf("failed to initialize tofu runner: %w", err)
			}

			logger.Info("Running tofu init...")
			if err := runner.Init(context.Background(), backendOpt); err != nil {
				return fmt.Errorf("tofu init failed: %w", err)
			}
			logger.Success("tofu init completed successfully.")
			return nil
		},
	}
}
