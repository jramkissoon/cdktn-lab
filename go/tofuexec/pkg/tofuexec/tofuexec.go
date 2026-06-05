package tofuexec

import (
	"context"
	"os"

	"github.com/opentofu/tofu-exec/tfexec"
)

type Runner struct {
	tf *tfexec.Tofu
}

func NewRunner(workingDir, execPath string) (*Runner, error) {
	tf, err := tfexec.NewTofu(workingDir, execPath)
	if err != nil {
		return nil, err
	}
	tf.SetStdout(os.Stdout)
	tf.SetStderr(os.Stderr)
	return &Runner{tf: tf}, nil
}

func (r *Runner) Init(ctx context.Context, backendConfig string) error {
	var opts []tfexec.InitOption
	opts = append(opts, tfexec.Upgrade(true))
	if backendConfig != "" {
		opts = append(opts, tfexec.BackendConfig(backendConfig))
		opts = append(opts, tfexec.Reconfigure(true))
	}
	return r.tf.Init(ctx, opts...)
}

func (r *Runner) Plan(ctx context.Context) (bool, error) {
	return r.tf.Plan(ctx)
}

func (r *Runner) Apply(ctx context.Context) error {
	return r.tf.Apply(ctx)
}

func (r *Runner) Destroy(ctx context.Context) error {
	return r.tf.Destroy(ctx)
}
