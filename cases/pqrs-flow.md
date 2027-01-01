[← Back to profile](../README.md)

# PQRS Flow

**Complete · v1.0.0**

A portal where people file requests and track them, with a protected panel for staff.

[View the repository →](https://github.com/OAlexProgramerO/pqrs-flow)

## The problem

Requests scattered across email, paper forms and social media get lost, answered late or never answered.

## Architecture

<img src="../assets/en/cases/pqrs-flow-architecture.svg" alt="PQRS Flow architecture" width="100%">

## Key decisions

| Decision | Why |
| --- | --- |
| No frontend framework or ORM | Shows DOM, SQL and REST fundamentals directly |
| SQLite with versioned migrations | Zero configuration and a single portable file |
| One validation module | Browser and server apply the same rules |
| Controller, Service, Repository | Each layer can be tested on its own |

## Security

- `scrypt` password hashes and server-side sessions that store only the token hash
- `HttpOnly`, `SameSite=Strict` cookie, CSRF protection and rate limits
- TOTP multi-factor authentication with recovery codes
- A wrong email and an unknown case number look the same on lookup

## Quality

Node test runner, Playwright browser smoke tests, axe accessibility checks, CI on Node 22 and 24.

## Release history

<img src="../assets/en/cases/pqrs-flow-history.svg" alt="PQRS Flow release history" width="100%">

## Known limits

- Both staff roles can see and change every request
- Password recovery needs an administrator with server terminal access
