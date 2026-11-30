# Validate every settings file and that the two skill copies match.
check:
    bash scripts/check.sh

# Refresh the Claude Code plugin's copy of the skill.
sync:
    cp skills/hulahoop/SKILL.md claude-code/skills/hulahoop/SKILL.md
