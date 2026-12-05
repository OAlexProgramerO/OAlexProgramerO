# PQRS Flow

English · [Español](README.es.md)

Repository: [OAlexProgramerO/pqrs-flow](https://github.com/OAlexProgramerO/pqrs-flow)

| | |
| --- | --- |
| Status | **COMPLETED** - v1.0.0, final stable local implementation |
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

## Anatomy

<img src="../../assets/en/anatomy/pqrs-flow.svg" alt="PQRS Flow anatomy" width="100%">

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

| Decision | Choice | Reason |
| --- | --- | --- |
| Frontend | Vanilla JavaScript with ES modules, served as static files | Strong fundamentals, one command runs everything, no build step |
| Database | SQLite through better-sqlite3 in WAL mode | Zero configuration and single-file portability |
| Migrations | Numbered SQL files, applied in order, one transaction each | A released migration is never edited; a new one is added |
| Authentication | Node's built-in crypto, with scrypt | No authentication library to audit |
| Compression | A middleware of under 200 lines | No extra dependency, covered by tests with real HTTP requests |
| Tests | Node's native test runner | No extra dependencies |

## Deep dives

### Data model

The model is conceptual: requests at the center, an append-only audit around them, and staff accounts with sessions, MFA and security events on the other side. Deadline rules and holidays are configuration that gets copied into each request when it is filed, so changing the calendar never rewrites history. The yearly case counter is incremented in the same transaction that inserts the request, so a failed insert never burns a number.

<img src="../../assets/en/diagrams/pqrs-data-model.svg" alt="PQRS Flow conceptual data model" width="100%">

<details>
<summary>The same model as a Mermaid ER diagram</summary>

```mermaid
erDiagram
    REQUEST ||--o{ STATUS_AUDIT : records
    REQUEST ||--o{ ATTACHMENT : has
    REQUEST ||--o{ REPLY : has
    REQUEST ||--|| DEADLINE_SNAPSHOT : captures
    REQUEST ||--o{ EMAIL_OUTBOX : queues
    STAFF_ACCOUNT ||--o{ SESSION : opens
    STAFF_ACCOUNT ||--o{ MFA_CODE : owns
    STAFF_ACCOUNT ||--o{ STATUS_AUDIT : acts_in
    DEADLINE_RULE ||--o{ DEADLINE_SNAPSHOT : copied_into
    HOLIDAY }o--o{ DEADLINE_SNAPSHOT : listed_in
    REQUEST {
        string case_number
        string type
        string status
        string requester_email
    }
    SESSION {
        string token_hash
        datetime idle_expiry
        datetime absolute_expiry
    }
```

</details>

### What the public can and cannot see

A lookup selects only the case number, type, status and dates, plus a published official response. A wrong email and an unknown case number follow the same path and return the same `404`, and attempts are rate limited per case number. The case number is removed from the address bar after the page reads it, the email never goes in a URL, and `Referrer-Policy: no-referrer` stops links from leaking either value.

<img src="../../assets/en/diagrams/pqrs-privacy.svg" alt="PQRS Flow public lookup privacy model" width="100%">

<details>
<summary>The same lookup as a Mermaid sequence</summary>

```mermaid
sequenceDiagram
    autonumber
    actor Citizen as Citizen
    participant API as Express API
    participant DB as SQLite
    Citizen->>API: case number and original email
    API->>API: rate limit per case number
    API->>DB: select by case number and email
    alt both match
        DB-->>API: status, type, dates and published response
        API-->>Citizen: progress timeline and official response
    else no match
        API-->>Citizen: 404, the same answer as an unknown case
    end
```

</details>

### Authentication and sessions

The cookie holds a random token and the database stores only its SHA-256 hash, so a leaked database cannot be replayed as sessions. Logging in rotates the session in one transaction. The CSRF token is an HMAC of the session token, so nothing extra is stored. Guards run in a fixed order, same-origin check, login and logout, session check and CSRF for every method that changes data, so a new route that writes data is protected without anyone remembering to add the check.

<img src="../../assets/en/diagrams/pqrs-auth-flow.svg" alt="PQRS Flow authentication flow" width="100%">

<details>
<summary>The same login as a Mermaid sequence</summary>

```mermaid
sequenceDiagram
    autonumber
    actor Staff as Staff member
    participant API as Express API
    participant DB as SQLite
    Staff->>API: email and password
    API->>API: rate limit per address and per account
    API->>DB: read the account and its scrypt hash
    API->>API: verify the password, one error for every failure
    opt MFA enabled
        Staff->>API: TOTP code or recovery code
        API->>API: verify the second factor
    end
    API->>DB: store only the SHA-256 hash of the session token
    API-->>Staff: cookie with __Host- prefix, HttpOnly and SameSite=Strict
    Staff->>API: request that changes data plus CSRF token
    API->>DB: change and audit row in one transaction
```

</details>

### Status workflow and deadlines

Every status change is one `BEGIN IMMEDIATE` transaction that reads the request, validates the transition, writes the new status and the audit row, and commits. Triggers refuse any `UPDATE` or `DELETE` on the audit table. Deadlines are calculated in UTC with the filing date as day zero, skipping weekends and configured holidays; the five business day warning is an operational alert, not a legal rule.

<img src="../../assets/en/diagrams/pqrs-status.svg" alt="PQRS Flow status workflow" width="100%">

<details>
<summary>The same workflow as a Mermaid state diagram</summary>

```mermaid
stateDiagram-v2
    direction LR
    state "Filed" as Filed
    state "In progress" as InProgress
    state "Answered" as Answered
    state "Closed" as Closed
    [*] --> Filed
    Filed --> InProgress
    InProgress --> Answered
    Answered --> Closed
    Closed --> [*]
    note right of Closed
        final state
    end note
```

</details>

### Email without losing requests

Notifications are queued transactionally and sent by an outbox worker that claims rows with fencing tokens and retries transient failures with bounded exponential backoff. Delivery is at-least-once, not exactly-once: a crash right after SMTP accepts a message can resend it. Email problems never decide whether a request or a response is saved.

<img src="../../assets/en/diagrams/pqrs-outbox.svg" alt="PQRS Flow email outbox" width="100%">

<details>
<summary>The outbox as a Mermaid state diagram</summary>

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Queued: same transaction as the change
    Queued --> Sending: worker claims the row
    Sending --> Sent: SMTP accepts
    Sending --> Retrying: transient failure
    Retrying --> Sending: bounded exponential backoff
    Sending --> Failed: permanent failure
    Sent --> [*]
    Failed --> [*]
```

</details>

### Secure attachments

Uploads are validated by extension, MIME type and file signature, stored with opaque identifiers under `data/attachments/` outside the public web root, and served only through request-scoped endpoints. Public listing, upload and download require requester email verification, and citizens only reach files marked public on their own request.

### Quality gates

A pre-push hook runs the same checks as CI. Lint, format check, unit, integration, API, authentication and audit suites, a coverage report, real-browser smoke tests and automated accessibility checks all run in CI, which tests on Node 22 and 24. Shutdown-signal tests run on Linux in CI and are skipped on Windows.

<img src="../../assets/en/diagrams/pqrs-quality.svg" alt="PQRS Flow quality gates" width="100%">

### Deployment, backup and restore

The Docker image runs as a non-root user, includes only production dependencies, binds to loopback by default and keeps the database and attachments in two named volumes. Backups are coordinated: the application is stopped, the database and attachments are copied with a SHA-256 manifest, and a restore validates checksums and SQLite integrity before replacing anything. One instance per SQLite volume is a design limit, not an oversight.

<img src="../../assets/en/diagrams/pqrs-deployment.svg" alt="PQRS Flow deployment" width="100%">

## How it grew

The project followed Semantic Versioning adapted to learning phases, from `0.0.1` to `1.0.0`, one capability per release.

<img src="../../assets/en/diagrams/pqrs-versions.svg" alt="PQRS Flow version history" width="100%">

## Known limits

> [!WARNING]
> Both staff roles can see every request, and rate-limit counters live in memory, so it runs as one process. There is no self-service password reset, and retention policies for audit data are not implemented. Passing automated tests does not make the system production-ready.
