# Asking the owner

Ask when a decision is the owner's: behaviour changes, deleting code whose use is unclear, new or replaced frameworks and libraries, a convention that contradicts the repo, anything destructive, merging someone else's work, or when two readings of the request lead to different work.

Don't ask what reading the code, the repo, `git` or `gh` can answer.

## How

- Use the multiple-choice question tool if the environment has one; otherwise a short numbered list.
- One decision per question. Recommendation first, marked as such.
- Each option: one line of evidence and its consequence.
- Batch questions: collect them, keep working on everything that doesn't depend on the answers, then ask once.
- With a fixed number of options per question (often 4), split long lists into grouped questions with multi-select.

## Example

> Files use two naming styles. Which should the repo follow?
> 1. **kebab-case (recommended)**: 34 of 40 files already use it, and it's the framework's documented convention. 6 files get renamed.
> 2. camelCase: matches the 6 newest files. 34 files get renamed.
> 3. Leave both: nothing changes; new files keep drifting.
