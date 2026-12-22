---
name: block-force-push
enabled: true
event: bash
action: block
pattern: git\s+push\b[^;&|\n]*(\s--force\b|\s--force-with-lease\b|\s-[a-zA-Z]*f\b|\s\+[^\s]+)
---

**Force push is forbidden in this repository** (AGENTS.md, current rule 2).

Fetch the latest `main`, merge it into your branch (rebase only commits you have not pushed yet), rerun the checks, push the branch with `git push -u origin <branch>` and open or update its pull request to `main`. Never resolve drift with a force push or `reset --hard`.
