# Containers and releases

Check only what the project ships. A website needs no npm package, a library needs no image.

## Release from the default branch

```text
PR with a version bump → approved merge → checks pass on the merge commit
  → tag and GitHub release → image and/or package → smoke test → move `latest`
```

Used when config `releases` is `on-main`. The merge approval is the release approval, so the PR must say "merging releases X.Y.Z".

| Check | Why |
|---|---|
| A PR that changes shipped code without a version bump fails | otherwise nothing is released |
| The job **fails visibly** when the tag already exists for another commit | two PRs with the same version: the second would silently never ship |
| `cancel-in-progress` is true only for pull requests | a new push must not cancel the release of the previous version |
| Tag, release and publishing run in one workflow run | a tag pushed with the default token starts no other workflow |
| Release needs the same commit's checks to have passed | never "the latest green run" |
| Re-running after a partial failure completes the missing part only | registries refuse to overwrite a version |
| Write permissions only on the release job | least privilege |
| An epic bumps the version once, at the highest level it needs | one PR, one release |
| Changelog entry exists for that version | readable releases |

Expression for concurrency: `cancel-in-progress: ${{ github.event_name == 'pull_request' }}`.

Tag step that covers the first two rules. Replace `SHIPPED` with the paths users receive and `VERSION` with the project's own source of truth; run it only after the checks of this commit passed, with full Git history:

```bash
set -euo pipefail
git fetch --quiet --tags origin
if git rev-parse --quiet --verify "refs/tags/v$VERSION^{commit}" >/dev/null; then
  if [ "$(git rev-parse "refs/tags/v$VERSION^{commit}")" = "$(git rev-parse HEAD)" ]; then
    echo "v$VERSION is this commit, continue with the parts still missing"
  elif git diff --quiet "v$VERSION" HEAD -- $SHIPPED; then
    echo "nothing shipped changed since v$VERSION"
  else
    echo "::error::v$VERSION is already released from another commit, raise the version"
    exit 1
  fi
else
  git tag "v$VERSION"
  git push origin "refs/tags/v$VERSION"
fi
```

The same comparison on pull requests (tag exists and shipped files differ) is the early check. It cannot see a second open PR with the same version, so the step above must still fail on the default branch.

## Container image

- Multi-stage, small maintained base pinned by digest with automatic updates, numeric non-root user, only runtime files, exec-form command, health check, stop signal handled.
- No secrets in build arguments, environment or layers; build secrets mounted.
- `.dockerignore` starts from the build context actually used (repository root in a monorepo).
- Start the built image and call its health route before publishing. Scan it before moving `latest`.
- GHCR: package linked to the repository (`org.opencontainers.image.source`), visibility checked, immutable version tag plus `latest`, platforms that users need, provenance and component list when public.

## npm package

- Trusted publishing with OIDC, no stored token. The registry validates the workflow file that was triggered, not a reusable one it calls.
- `files` allowlist; inspect `npm pack --dry-run`; publint and Are the Types Wrong pass; install the tarball in an empty project and import it.
- Provenance on, `engines` true, prereleases never on `latest`.

## Documentation against code

Every command, path, variable, port, version and default in Markdown is compared with the code. README first screen says what it is, how to run it and what it looks like. Links checked. One source for agent instructions.

## No CI quota

With `no_ci: local-checks` the full suite runs locally once per epic with bounded parallelism, results go in the PR, and the release waits until CI is available again. Never describe local results as CI.
