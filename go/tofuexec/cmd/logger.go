package main

import (
	"os"

	"github.com/kris-nova/logger"
)

func initLogger() {
	// Configure kris-nova/logger
	logger.Writer = os.Stderr
	logger.BitwiseLevel = logger.LogEverything
}
