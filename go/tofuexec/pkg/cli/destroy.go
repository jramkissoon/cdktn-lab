package cli

import (
	"context"
	"fmt"

	"cdktn-lab/tofuexec/pkg/tofuexec"
	"github.com/kris-nova/logger"
	"github.com/spf13/cobra"
)

func NewDestroyCmd(cfg Config) *cobra.Command {
	return &cobra.Command{
		Use:   "destroy [stack-name]",
		Short: "Destroy OpenTofu-managed infrastructure",
		Args:  cobra.ExactArgs(1),
		RunE: func(cmd *cobra.Command, args []string) error {
			stackName := args[0]
			workDir, _, err := cfg.ResolvePaths(stackName)
			if err != nil {
				return err
			}

			logger.Info("Found tofu binary: %s", cfg.GetTofuPath())
			logger.Info("Found working directory: %s", workDir)

			runner, err := tofuexec.NewRunner(workDir, cfg.GetTofuPath())
			if err != nil {
				return fmt.Errorf("failed to initialize tofu runner: %w", err)
			}

			logger.Info("Running tofu destroy...")
			if err := runner.Destroy(context.Background()); err != nil {
				return fmt.Errorf("tofu destroy failed: %w", err)
			}
			logger.Success("tofu destroy completed successfully.")
			return nil
		},
	}
}
