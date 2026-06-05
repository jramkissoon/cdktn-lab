package cli

type Config interface {
	GetTofuPath() string
	GetWorkspace() string
	ResolvePaths(stackName string) (workDir string, backendOpt string, err error)
}
