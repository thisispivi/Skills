---
name: quality-validation
description: Add or fix runtime validation at trust boundaries - request bodies, query and route params, forms, environment variables, config files, external API and webhook responses, storage, database JSON, imported files - using Zod in TypeScript (pydantic in Python), one schema per contract with types inferred from it, strict inputs against mass assignment, fail-fast config, and one consistent validation error format. Replaces unsafe casts on external data. Use for "add validation", "use zod", "validate env vars", "remove the as casts", "type-safe API input", or when an audit flags unvalidated external data.
---

# Runtime validation at trust boundaries

TypeScript types disappear at runtime. Data that crosses a trust boundary is `unknown` until a schema parses it. Internal, already-validated objects don't need schemas.

## Ask, don't guess

Ask (multiple-choice question tool if available, otherwise a short numbered list; recommendation first, one line of evidence, consequence of each option) when:
- the project already uses another validator (Valibot, Yup, Joi, ArkType, class-validator, AJV, io-ts): keep it, or migrate to Zod? Never mix two for the same job without a decision;
- tightening a schema would reject input that current clients may send (show the example);
- unknown keys on a public input should be rejected or stripped;
- the error response format would change for existing clients.

## 1. Library

- TypeScript/JavaScript: Zod. Check the installed major (`zod` in the manifest) and use that version's API. Zod 4: `z.email()`, `z.url()`, `z.uuid()`, `z.strictObject()`, `z.flattenError()`/`z.treeifyError()`, `error` param for messages. Zod 3: `z.string().email()`, `.strict()`, `error.flatten()`. Look up the docs for anything you're unsure of; don't mix the two APIs.
- Python: pydantic v2 (`BaseModel`, `model_validate`, `pydantic-settings` for env).
- Other stacks: the ecosystem's standard; ask if there's no clear one.
- Runtime dependency, not dev dependency.

## 2. Find the boundaries

Search and list every place untrusted data enters:

- HTTP: `req.body`, `req.query`, `req.params`, headers, cookies, form data, file uploads, server actions, tRPC/GraphQL inputs.
- `process.env` / `os.environ` reads outside one config module.
- `JSON.parse(`, `await res.json()`, `response.data`, SDK responses from services you don't control, webhooks, queue messages.
- `localStorage`, `sessionStorage`, `URLSearchParams`, `location`, `postMessage`.
- Database JSON columns, imported JSON/CSV/YAML files, CLI args.

Unsafe patterns to grep: `as [A-Z]\w+` near those sources, `as unknown as`, `<T>JSON.parse`, `!` on external values, `any` parameters in handlers.

## 3. Rules

- **One schema per contract**, next to the domain that owns it (`users/user.schema.ts`), types inferred: `type User = z.infer<typeof UserSchema>`. Delete the hand-written duplicate interface. Shared frontend/backend contracts live in one intentional shared module.
- **Validate once at the edge**, pass the typed result inward. No re-parsing in trusted inner functions.
- **Inputs are strict where it matters**: public and security-sensitive inputs reject unknown keys. Create and update operations get explicit schemas listing exactly the writable fields; never spread a request object into a database write.
- **Coercion only where the input is text by nature** (query, params, env, form). Transforms normalise (trim, lowercase email); business logic stays out of schemas.
- **Constraints say the real rule**: lengths, ranges, enums, formats, max array sizes (also limits abuse).
- **Environment**: one config module parses `process.env` once at startup, fails fast with a readable list of what's wrong (never printing secret values), and exports a typed object. The rest of the code imports the config, not `process.env`. `.env.example` lists exactly the schema's variables with fake values.
- **External responses**: parse with `safeParse`; on failure log the path of the mismatch (not the payload if it can hold personal data) and return a controlled error.
- **One error format** for every route, for example:
  ```json
  { "error": "VALIDATION_ERROR", "message": "Invalid request.", "fields": { "email": "Invalid email address." } }
  ```
  Built by one shared helper or middleware from the schema error. No stack traces, raw payloads or schema internals in responses.
- Validation is not authorization: a valid payload can still be a forbidden operation. Keep ownership and permission checks.

## 4. Tests

For each important schema: accepted realistic input, rejected malformed input, boundary values, coercion and defaults, optional vs nullable, unknown keys on strict inputs, security-sensitive fields (role, ownerId, price) that must not be writable. One test for the env loader failing fast. Route tests for the error format.

## 5. Ship

Verify with `repo-check`, then `git-ship` (`refactor/runtime-validation`, or `fix/…` when it closes a real hole). In the report list: boundaries now validated, schemas consolidated, casts removed, behaviour changes for clients.
