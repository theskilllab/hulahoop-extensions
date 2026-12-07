# The e2e scripts add the repository before they set the workflow

project gotcha

tests/e2e/loop.sh, installed.sh and environments.sh create the agents (ada, bram), call addRepo and wait for onboarding, and only then call setWorkflow. Until then the workspace reads the default document, which names `Implementer`. Anything that makes onboarding depend on the workflow document must move setWorkflow before addRepo in all three. CI runs them (ci.yml); `just test` does not.
