# GCC WealthTech

A wealth management prototype for GCC banks and their customers. The Next.js app presents bank-branded onboarding, portfolio, and investing-goal workflows. The FastAPI service and the app's demo routes let developers explore the workflows using sample data.

## What to review

- **Bank-branded views** — Open the bank selector or visit `/fab`, `/hsbc`, or `/rajhi` to see the sample tenant experiences.
- **Portfolio and goals** — Browse sample accounts and portfolio summaries, then explore the goal setup and progress views.
- **Onboarding and reporting** — Explore the KYC, documents, and tax views, including sample FATCA, CRS, and Zakat workflows.

## Repository layout

| Path | Responsibility |
| --- | --- |
| [wealth-platform-user-app](wealth-platform-user-app) | Next.js App Router frontend, tenant themes, and demo API routes |
| [Tenant routes](wealth-platform-user-app/src/app/%5Btenant%5D) | Portfolio, goals, onboarding, and tax screens |
| [Frontend API client](wealth-platform-user-app/src/lib/api-client.ts) | Disabled service integration boundary |
| [wealth-platform-backend](wealth-platform-backend) | FastAPI service, SQLAlchemy models, and PostgreSQL configuration |
| [API entry point](wealth-platform-backend/app/main.py) | FastAPI public read-only sample endpoints |
| [Backend tests](wealth-platform-backend/tests) | Pytest suite, including bank endpoint tests |

## Run locally

Use Node.js and npm, and Docker with Compose for the backend's documented container setup. Use development-only settings from the [backend environment example](wealth-platform-backend/.env.example). For the database and migration commands, follow the [backend setup guide](wealth-platform-backend/README.md).

```bash
cd wealth-platform-backend
cp .env.example .env
# Review the example values, then configure local development credentials.
docker compose up --build
```

In a second terminal, from the repository root:

```bash
cd wealth-platform-user-app
npm ci
npm run dev
```

Open `http://localhost:3000`. The browser sample UI uses only local fixtures; it does not connect to the FastAPI service or any provider. The sample backend can be explored separately at localhost:8000/docs.

## Demo limits

This release is a public, read-only synthetic sandbox, not a financial service. Bank names illustrate theme examples without affiliation. The actual mounted FastAPI and Next.js API surfaces accept no writes, credentials or payments. No private accounts, sessions, documents or user-specific data are present. Static sample snapshots are not current market values; the displayed returns and scenarios are illustrations, not forecasts. Goal inputs are local-only and discarded when leaving the preview. No real tax, KYC, investment or trading activity is supported.

Unwired backend modules are retained as engineering drafts and must not be mounted as-is: real identity verification, strict tenant/owner authorization, encryption/key and session handling, audit trails, privacy and regulatory review, provider verification, load/soak and recovery testing are all release blockers. Public identical fixtures across themes cannot constitute evidence of real tenant isolation.

Run backend contract checks from the backend folder: `python -m pytest` (no DB/provider). Run the frontend build via `npm ci && npm run build`; then start the app locally and run `node tests/sandbox-smoke.mjs` from the frontend folder. The smoke test requires only localhost, never a real bank/provider.

[Frontend guide](wealth-platform-user-app/README.md) · [Backend guide](wealth-platform-backend/README.md) · [Janmejay Singh Rathore](https://github.com/JSR2406)

## Engineering review

| Implementation area | Code or documentation |
| --- | --- |
| Next.js customer and portfolio interface | [`wealth-platform-user-app`](wealth-platform-user-app) |
| FastAPI service | [`wealth-platform-backend`](wealth-platform-backend) |

Review onboarding, holdings and goal flows using sample data. Distinguish mock banking integrations from a deployed financial service. [Documentation PR](https://github.com/JSR2406/GCC-WEALTH-INVESTMENT-PLATFORM-/pull/1).

For code review, open a scoped [issue](https://github.com/JSR2406/GCC-WEALTH-INVESTMENT-PLATFORM-/issues) or [pull request](https://github.com/JSR2406/GCC-WEALTH-INVESTMENT-PLATFORM-/pulls) with a reproducible case and the relevant verification result.

## January 2, 2027 reviewer QA update

The mounted sample API and UI are deterministic fictional fixtures, not banking, a trading agent or genuine financial advice. No model, RAG, MCP, A2A or provider integration is required to review this design. Real identity and tenant isolation, genuine verified provider/account data and regulatory review remain blocked; never enable live transactions based on a synthetic test.

Draft #2 had no exact-head hosted CI. The new reviewer-only workflow installs the intentionally minimal `wealth-platform-backend/requirements-reviewer.txt` profile, checks dependency consistency and the existing 21 API contracts, then independently performs the locked frontend install, explicit strict type check, build, local 19-case smoke and advisory check. Because the original Next configuration bypasses type checking, the workflow invokes `tsc --noEmit` separately. It starts the compiled standalone frontend on localhost only, performs no real bank/provider/DB access, and kills the process at job end. No keys are injected. First hosted result is pending; prior local results are historical.

Local safe checks: from the backend folder use `python -m venv .reviewer-venv`, activate the isolated environment, `python -m pip install -r requirements-reviewer.txt`, then `python -m pytest -q tests/test_banks.py`. The full legacy requirements and database launcher are not needed for this read-only exercise. Frontend: `npm ci --ignore-scripts && npx --no-install tsc --noEmit && npm run build`; run the standalone build with `HOSTNAME=127.0.0.1 PORT=3000 node .next/standalone/server.js` (set environment variables in your shell on Windows), then `node tests/sandbox-smoke.mjs` in another local terminal. Stop the server afterward.
