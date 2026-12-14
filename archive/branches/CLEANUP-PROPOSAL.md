# Proposal: clean up branches

**Status: proposal. Nobody deletes anything until the leads and branch authors have checked it.**

The repo had 525 branches besides `main` on 2026-12-13. Each one was checked against `main` (`git merge-tree` against main, plus the PR record):

| Group | Count | Why it is safe | List |
|---|---|---|---|
| A. Fully merged | 208 | every commit is already in `main` | [safe-to-delete.tsv](safe-to-delete.tsv) |
| A. Merged PR, tip unchanged | 242 | the branch tip is exactly the head of a merged PR | same |
| A. Content already in main | 7 | merging the branch would change no file | same |
| B. Unmerged work | 68 | not safe yet: copied in full into [this archive](README.md) and into Knowledge-Base `research-intake/` | [manifest.json](manifest.json) |

## Steps

1. **Check (now to one week after this PR is posted).** Authors look up their branches in `safe-to-delete.tsv` and the archive index. Anyone who wants a branch kept says so on the PR, and it moves to a keep list.
2. **Delete group A (457)** after that week, by a maintainer. Every tip SHA is recorded in the TSV, and GitHub keeps commits referenced by PRs, so any branch can be restored:
   `git push origin <tip_sha>:refs/heads/<branch>`
3. **Group B (68)** stays until the leads record the retention decision (see [README](README.md)) and the copies it calls for are merged. Then:
   - branches with an **open PR** stay until that PR is merged or closed, and are deleted afterwards
   - the others are deleted. The archive copy plus the tip SHA in `manifest.json` is the record.
4. **Afterwards:** turn on "Automatically delete head branches" in repo settings, so merged PR branches stop piling up.

Deletion needs push rights on non-`contrib/**` branches, so a maintainer runs it:

```sh
tail -n +2 archive/branches/safe-to-delete.tsv | cut -f2 | xargs -n 20 git push origin --delete
```
