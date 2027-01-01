# How new code is written

1. **Look first.** Search for an existing function, component, schema or dependency that does the job. Read the written guidelines and one neighbouring file of the same kind, and match them.
2. **Fix the test before the code.** A bug gets a test that fails for the right reason. A refactor gets tests that pin today's behaviour. Run it on the old code and record the failure. Tests that pin existing behaviour pass on both: report them apart, they prove no fix.
3. **Write the smallest change that truly solves the issue.** Standard library, then an installed dependency, then a new maintained one approved in the issue. Never handwrite authentication, cryptography, validation, parsing of known formats, dates or currency conversion. In the browser prefer a native feature that every supported browser has; with `modern_web` enabled read its guide first (specialists.md). Amounts in one currency as whole cents need no library.
4. **Types.** No `any`, forced casts, non-null assertions or suppressions without a reason in the PR. External data is parsed once at the edge by the repository's validation library and types derive from that schema.
5. **Join what is the same idea, leave apart what only looks alike.**
6. **Limits.** New input has a maximum size, new loops over it a bounded cost, new outbound calls a timeout.
7. **Anything the user sees**: read [ui-craft.md](ui-craft.md) before writing it and run its §5 on the rendered result. Keep the existing look; a change of identity needs the owner's approval in the issue.
8. **Targeted checks**, then reread the diff with four questions: is it correct, is it safe, is it simple, does it match the rest? Try to break it once: empty, huge, repeated, concurrent, failing dependency.
9. **Full suite once per epic**, or once per standalone issue. Locally cap parallel workers so the machine stays usable.

A lockfile that cannot be installed is a blocker of its own: regenerate it with the package manager in a separate first commit if the approved scope allows dependency changes, otherwise stop and ask. Never work around it silently.

Tooling issues are done only when a fake error makes the new gate fail and the real code makes it pass.
