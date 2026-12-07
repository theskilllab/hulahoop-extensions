# crates/server/skills/hulahoop.md is a hash-pinned copy of hulahoop-extensions; edit upstream first

project gotcha

skills.rs test the_tools_skill_is_the_upstream_copy pins its sha256 and length to a commit of skills/hulahoop/SKILL.md in hulahoop-extensions. A local edit fails `just test`. Change the upstream skill, then copy it byte for byte with the new hash. Also: run-contract.md goes into every prompt, so naming a run-only tool there puts it in every prompt (repo_choice tests check a one-repo prompt has no `choose_repository`).
