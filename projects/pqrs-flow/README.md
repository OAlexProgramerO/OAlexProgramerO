# PQRS Flow

English · [Español](README.es.md)

Repository: [OAlexProgramerO/pqrs-flow](https://github.com/OAlexProgramerO/pqrs-flow)

| | |
| --- | --- |
| Status | v1.0.0, final local implementation |
| Stack | JavaScript · Node.js 22 · Express · SQLite (better-sqlite3) · Docker |
| Quality | node:test · ESLint · Prettier · Playwright · axe-core · GitHub Actions on Node 22 and 24 |

<img src="../../assets/en/stats/pqrs-flow.svg" alt="PQRS Flow key facts" width="100%">

## The problem

Many organizations still handle feedback, complaints and requests through scattered emails, paper forms or social media messages. Requests get lost, responses are late and people are left without answers. PQRS stands for Peticiones, Quejas, Reclamos y Sugerencias: petitions, complaints, claims and suggestions.

## What it does

PQRS Flow gives an organization one place to receive and resolve those requests, with two sides that share one database.

**For citizens**
- A responsive form returns a unique case number such as `PQRS-2026-000001`.
- A tracking page needs only the case number and the original email, with no account.
- The tracking page shows a progress timeline, a public activity history and the official response once staff publish it.
- Attachments can be listed, uploaded and downloaded after verifying the requester email.

**For staff**
- A protected panel under `/admin/` with search, filters by status, type and date, sorting and a detail page per request.
- A status workflow, Filed → In progress → Answered → Closed, where closed is final and two people cannot change the same request at once.
- Replies, internal notes, assignment, business-day deadlines with a configurable holiday calendar, reports and a filtered CSV export.
- Administrators manage accounts and roles, review security events and see email-outbox health.

<img src="../../assets/en/diagrams/pqrs-lifecycle.svg" alt="PQRS Flow request lifecycle" width="100%">

## Architecture

The backend is layered as routes, controllers, services and repositories. Services hold the business rules; repositories hold the SQL. The staff repositories are separate from the public one, so a public route can never reach an audit query by mistake.

<img src="../../assets/en/diagrams/pqrs-architecture.svg" alt="PQRS Flow architecture" width="100%">

```text
backend/         REST API and database layer
frontend/        public interface (submit and track)
frontend-admin/  staff panel served under /admin behind a login
shared/          code used by both browser and server
docs/            requirements, architecture, API reference, operations
```

### Decisions worth knowing

| Decision | Choice | Reason |
| --- | --- | --- |
| Frontend | Vanilla JavaScript with ES modules, served as static files | Strong fundamentals, one command runs everything, no build step |
| Database | SQLite through better-sqlite3 in WAL mode | Zero configuration and single-file portability |
| Migrations | Numbered SQL files, applied in order, one transaction each | A released migration is never edited; a new one is added |
| Authentication | Node's built-in crypto, with scrypt | No authentication library to audit |
| Compression | A middleware of under 200 lines | No extra dependency, covered by tests with real HTTP requests |
| Tests | Node's native test runner | No extra dependencies |

## Engineering highlights

**Privacy by design.** A lookup selects only the case number, type, status and dates. A wrong email and an unknown case number follow the same path and return the same `404`. The case number is removed from the address bar after the page reads it, the email never goes in a URL, and `Referrer-Policy: no-referrer` stops links from leaking it.

**Atomic case numbers.** The yearly counter is incremented in the same transaction that inserts the request, so a failed insert never burns a number.

**Sessions that survive a database leak.** The cookie holds a 32-byte random token and the database stores only its SHA-256 hash. Sessions have an absolute end and an idle end, and logging in rotates the session in one transaction. The CSRF token is an HMAC of the session token, so nothing extra is stored.

**A status change is never half-done.** One `BEGIN IMMEDIATE` transaction reads the request, checks the allowed transition, updates the row and writes the audit record. Triggers refuse any `UPDATE` or `DELETE` on the audit table.

**Guards in a fixed order.** Same-origin check, login and logout, session check and CSRF for every method that changes data. A new route that changes data is protected without anyone remembering to add the check.

**Secure attachments.** Uploads are validated by extension, MIME type and file signature, stored with opaque identifiers outside the public web root and served only through request-scoped endpoints.

**Deadlines that do not rewrite history.** Each request stores the rule version, due date and holiday dates at the moment it was filed. Changing the configuration later affects only new requests.

**Email without losing requests.** Notifications are queued transactionally in an outbox with a polling worker, fencing tokens on claims and bounded exponential backoff. Delivery is at-least-once, not exactly-once, and email problems never decide whether a request is saved.

**Operations.** Coordinated SQLite and attachment backups with checksum validation, a restore command that checks integrity first, and a non-root Docker image with persistent volumes.

## How it grew

The project followed Semantic Versioning adapted to learning phases, from `0.0.1` to `1.0.0`, one capability per release.

<img src="../../assets/en/diagrams/pqrs-versions.svg" alt="PQRS Flow version history" width="100%">

## Known limits

Both staff roles can see every request, and rate-limit counters live in memory, so it runs as one process. There is no self-service password reset, and retention policies for audit data are not implemented. Passing automated tests does not make the system production-ready.
