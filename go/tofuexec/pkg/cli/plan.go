package cli

import (
	"context"
	"fmt"

	"cdktn-lab/tofuexec/pkg/tofuexec"
	"github.com/kris-nova/logger"
	"github.com/spf13/cobra"
)

func NewPlanCmd(cfg Config) *cobra.Command {
	return &cobra.Command{
		Use:   "plan [stack-name]",
		Short: "Generate and show an execution plan",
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

			logger.Info("Running tofu plan...")
			changes, err := runner.Plan(context.Background())
			if err != nil {
				return fmt.Errorf("tofu plan failed: %w", err)
			}

			if changes {
				logger.Info("OpenTofu plan finished: changes detected.")
			} else {
				logger.Info("OpenTofu plan finished: no changes.")
			}
			return nil
		},
	}
}
