# Run state and resume

GitHub is the source of truth for remote state. The run file only remembers what this run decided and did, so a crash or time limit can resume without redoing or duplicating work.

## File

`<git-common-dir>/dev-skills/runs/<run-id>.json`, run ID `YYYYMMDD-HHMMSS`. No tokens, secrets, raw logs or personal data.

```json
{
  "run_id": "20261216-142500",
  "scope": "issues 42 57 63",
  "integration": "batch",
  "base_branch": "main",
  "base_sha": "<sha at start>",
  "items": [
    {"ref": "#42", "kind": "issue", "stage": "pr-open", "branch": "fix/42-modal-focus",
     "pr": 71, "head_sha": "<sha>", "merge_sha": null, "reason": null, "next": "wait for checks"}
  ],
  "decisions": ["owner approved batch merge 2026-12-16"],
  "next_action": "/dev-skills:solver resume"
}
```

## Stages

`planned → approved → ready → implementing → local-verified → pr-open → checks-pending → merge-ready → merged → base-verified → done`

An epic is one item: `--item "#12:epic:#13,#14"`. Record finished issues right after each commit by repeating the current stage: `state set <run-id> "#12" implementing done_issues='["#13"]'` (the full list each time). `decision="…"` and `next_action="…"` on any `state set` update the run itself. The helper refuses `local-verified` while an issue is unfinished; when one leaves the epic, shorten `issues` in the same call and say why in `reason`.

Without a remote the item ends as `pr-only` with reason "no remote", and `resume` has nothing left to do until one exists. Tick the backlog checkboxes in the commit that satisfies them.

Side states from any stage: `blocked`, `needs-decision`, `failed`, `cancelled`, `skipped`, `pr-only`, always with `reason` and `next`. Issue closure is tracked separately from `done`.

## Helper

```bash
python3 <skill-dir>/scripts/devskills.py state new --scope "issues 42 57" --integration batch --base main --base-sha <sha> --item "#42:issue" --item "#57:issue"
python3 <skill-dir>/scripts/devskills.py state set <run-id> "#42" pr-open pr=71 head_sha=<sha> branch=fix/42-modal-focus
python3 <skill-dir>/scripts/devskills.py state show [<run-id>]      # latest run if omitted
```

`state set` refuses a stage transition that skips required steps (for example `implementing → merged`) and prints the allowed next stages. Without Python, edit the JSON by hand and keep the same fields.

## Resume

1. Load the latest unfinished run (or the one named).
2. Re-check identity, permissions, policy and base health (delivery.md §0).
3. Reconcile every item against GitHub before acting: does the branch exist, which PR has that head, what is its state, head SHA, checks; was it merged and with which SHA; did the issue close. Update the stage from what GitHub says.
4. Never replay a mutation blindly: before creating an issue search by finding ID, before creating a PR search by head branch, before merging check the PR is still open and its head equals the recorded SHA.
5. Continue from each item's real stage.
