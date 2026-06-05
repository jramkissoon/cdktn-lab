package app

import (
	"os"

	"cdktn-lab/tofuexec/pkg/cli"
	"github.com/spf13/cobra"
)

var RootCmd = &cobra.Command{
	Use:   "tofuexec",
	Short: "tofuexec is a CLI runner for OpenTofu stacks",
	Long:  `A command-line wrapper to manage OpenTofu lifecycle (init, plan, apply, destroy).`,
	PersistentPreRun: func(cmd *cobra.Command, args []string) {
		// Fallbacks from environment variables if not set via flags
		if Config.WorkspacePath == "" {
			Config.WorkspacePath = os.Getenv("TOFU_WORKSPACE_PATH")
			if Config.WorkspacePath == "" {
				Config.WorkspacePath = "."
			}
		}
		if Config.TofuPath == "" {
			Config.TofuPath = os.Getenv("TOFU_PATH")
			if Config.TofuPath == "" {
				Config.TofuPath = "tofu"
			}
		}
		if Config.Workspace == "" {
			Config.Workspace = os.Getenv("TF_WORKSPACE")
		}
	},
}

func init() {
	RootCmd.PersistentFlags().StringVarP(&Config.WorkspacePath, "workspace-path", "d", "", "workspace path pointing to cdkout (default: $TOFU_WORKSPACE_PATH or '.')")
	RootCmd.PersistentFlags().StringVarP(&Config.TofuPath, "tofu-path", "p", "", "path to OpenTofu binary (default: $TOFU_PATH or 'tofu')")
	RootCmd.PersistentFlags().StringVarP(&Config.Workspace, "workspace", "w", "", "OpenTofu workspace (default: $TF_WORKSPACE)")

	// Register subcommands from the cli package
	RootCmd.AddCommand(cli.NewInitCmd(&Config))
	RootCmd.AddCommand(cli.NewPlanCmd(&Config))
	RootCmd.AddCommand(cli.NewApplyCmd(&Config))
	RootCmd.AddCommand(cli.NewDestroyCmd(&Config))
}

func Execute() {
	if err := RootCmd.Execute(); err != nil {
		os.Exit(1)
	}
}
