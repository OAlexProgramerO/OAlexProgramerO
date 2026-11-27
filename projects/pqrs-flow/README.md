# PQRS Flow

English · [Español](README.es.md)

Repository: [OAlexProgramerO/pqrs-flow](https://github.com/OAlexProgramerO/pqrs-flow)

| | |
| --- | --- |
| Status | v1.0.0, final local implementation |
| Stack | JavaScript · Node.js 22 · Express · SQLite (better-sqlite3) · Docker |
| Quality | node:test · ESLint · Prettier · Playwright · axe-core · GitHub Actions |

## Problem

Many organizations still handle feedback, complaints and requests through scattered emails, paper forms or social media messages. Requests get lost, responses are late and people are left without answers.

## Solution

A single system with two sides:

- **Public portal**: a responsive form that returns a unique case number such as `PQRS-2026-000001`, and a tracking page that needs only the case number and the requester email.
- **Staff panel** under `/admin/`: login, search and filters, status workflow (Filed → In progress → Answered → Closed), replies, internal notes, assignment, deadlines, reports and CSV export.

## Highlights

- Case numbers generated atomically, one counter per year.
- Validation rules shared by browser and server in a single module.
- Privacy by design: public lookup exposes only status, type, dates and a published official response; a wrong email and an unknown case number look the same.
- Scrypt password hashes, opaque server-side sessions, HttpOnly and SameSite cookies, CSRF protection, TOTP MFA with one-time recovery codes.
- Role-based access and append-only audit trails for status changes, accounts and security events.
- Business-day deadlines with an administrator-managed holiday calendar, snapshotted on every request.
- Secure attachments validated by extension, MIME type and file signature, stored outside the public web root.
- Transactional email outbox with bounded exponential backoff.
- Coordinated SQLite and attachment backups with checksum validation and restore.
- Hardened Docker image running as a non-root user with persistent volumes.

## Architecture

```text
Routes → Controllers → Services → Repositories → SQLite
              ↑
         Middlewares: request id, compression, rate limits,
         session and CSRF checks, JSON error handling
```

```text
backend/         REST API and database layer
frontend/        public interface (submit and track)
frontend-admin/  staff panel served behind a login
shared/          code used by browser and server
docs/            requirements, architecture, API reference
```

## Known limits

Both staff roles can see every request, rate-limit counters live in memory, and there is no self-service password reset. Passing automated tests does not make the system production-ready.
