# `preservation/20261024/pickyour.ai-a8e85c`

- Status: pending the leads' retention decision (see the disposition ledger)
- Branch: [preservation/20261024/pickyour.ai-a8e85c](https://github.com/Pick-Your-AI/pick-your-ai-research/tree/preservation/20261024/pickyour.ai-a8e85c) (may be deleted later, use the tip SHA)
- Tip commit: [`cbcef35822e08a72b39cb916bba6e7d0e2d9516f`](https://github.com/Pick-Your-AI/pick-your-ai-research/commit/cbcef35822e08a72b39cb916bba6e7d0e2d9516f)
- Forked from main at: `e3c2f40165abf792376e9ff4adb1efa44cbb9030`
- Last commit: 2026-10-24T12:39:35-04:00 by Timothy Wayne Gregg: Preserve local workspace changes before GitHub archival (pickyour.ai) [skip ci]
- Commit authors: Timothy Wayne Gregg
- PR authors: no PR
- License: MIT (source repo LICENSE, copyright Pick Your AI contributors)
- PRs: none
- Against current main: conflict merge
- Files: 103 added, 1 modified, 0 deleted

`files/` holds the branch's version of every added or modified file, at the same path as in the repo.
`changes.patch` is the full diff from the fork point (`git apply` it on that commit to rebuild the branch).

Renamed so agent tools do not load them as instructions (original content unchanged; `changes.patch` keeps the real paths):

- `.agents/skills/ai-usage-ledger/AGENTS.md` -> `.agents/skills/ai-usage-ledger/AGENTS.md.archived`
- `.agents/skills/ai-usage-ledger/SKILL.md` -> `.agents/skills/ai-usage-ledger/SKILL.md.archived`
- `.codex/` -> `.codex.archived`
- `.mcp.json` -> `.mcp.json.archived`
