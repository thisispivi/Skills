# Asking the owner

Don't ask what reading the code, the repo, the config, `git` or `gh` can answer. Don't ask again what the config or this run already settled.

## Always ask before

- irreversible or destructive operations, deleting a branch with unmerged work, deleting data;
- behaviour, API, schema or public-name changes nobody approved;
- new or replaced frameworks, libraries, external services, recurring costs, global installs;
- production or shared-environment access, deploys, releases, tags, publishing;
- merging, closing or editing someone else's PR or branch; dismissing a review;
- conflict resolution where both sides changed the same logic;
- publishing an issue that contains security detail;
- when two readings of the request lead to different work.

Config pre-authorisation (`merge_approval: auto`, `issue_publish: routine`) removes routine questions only. It never covers the list above, required reviews or platform permission prompts.

## How

- Use the host's multiple-choice question tool if it has one; otherwise a short numbered list.
- One decision per question, recommendation first and marked. Each option: one line of evidence and its consequence.
- Batch: keep working on everything that doesn't depend on the answer, then ask once.
- Show the effective plan or diff that the answer approves.

## Example

> Files use two naming styles. Which should the repo follow?
> 1. **kebab-case (recommended)**: 34 of 40 files use it and the framework documents it. 6 renames.
> 2. camelCase: matches the 6 newest files. 34 renames.
> 3. Leave both: nothing changes; new files keep drifting.
