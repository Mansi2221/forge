# Contributing

Thanks for your interest in Forge. This repo is split into two parts: a FastAPI backend in `api/` and a Next.js frontend in `web/`. Each has its own dependencies and runs independently.

## Setup

### Backend (`api/`)

```bash
cd api
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

Create an `.env` in `api/` with your model keys. At minimum:

```
ANTHROPIC_API_KEY=...
```

Add `OPENAI_API_KEY` or `GOOGLE_API_KEY` to exercise the side-by-side evaluation.

Run the server:

```bash
uvicorn app.main:app --reload
```

### Frontend (`web/`)

```bash
cd web
pnpm install
pnpm dev
```

The frontend expects the backend on `http://localhost:8000` by default.

## Tests

Backend tests use pytest:

```bash
cd api
pytest
```

The frontend runs TypeScript in strict mode; `pnpm build` is the fastest check.

## Opening a pull request

- One concern per PR. A refactor plus a feature in the same PR will be asked to split.
- Keep the diff small. If a change grows past ~300 lines, file an issue first so the shape can be agreed before you invest.
- For bug fixes: include a regression test that fails on `main` and passes with your change.
- For new features in the agent graph: state the trade-off in the PR body (why add a new node vs extend an existing one).
- The guardrails module (`api/app/guardrails/`) is intentionally conservative — propose new patterns as additions, not rewrites of existing ones.

## Where things live

- `api/app/agents/` — the 4-agent LangGraph workflow (Planner → Researcher → Executor → Reviewer)
- `api/app/rag/` — document chunking, embedding, retrieval
- `api/app/eval/` — LLM-as-judge evaluation harness
- `api/app/guardrails/` — prompt-injection, PII, toxicity, hallucination checks
- `web/src/` — Next.js app router, components, API client

## Reporting bugs

File an issue with: expected behavior, actual behavior, minimal repro (curl against the running backend is ideal), and the commit SHA you're on. A PR is welcome but not required.
