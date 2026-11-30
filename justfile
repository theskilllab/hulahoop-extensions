# Nothing to install: the checks need only what the dev shell provides.
setup:
    @true

# Validate every settings file and that the two skill copies match.
test:
    bash scripts/check.sh

# The same checks, under the name CI and people use.
check: test

# Refresh the Claude Code plugin's copy of the skill.
sync:
    cp skills/hulahoop/SKILL.md claude-code/skills/hulahoop/SKILL.md
