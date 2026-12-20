# Jira Test Plan Generator

Enter a Jira ID → backend reads the issue (read-only) → LLM fills `01_plan/TestPlan_template.md` → plan shown in the UI.

**Run:** `npm install && npm run dev` → http://localhost:3001

**Config:** the backend loads the nearest parent `.env` (`JIRA_BASE_URL`, `JIRA_EMAIL`, `JIRA_API_TOKEN`, `GROQ_API_KEY`). The Settings page can override them (saved server-side in the gitignored `settings.local.json`). Secrets are never sent to the browser. Ollama needs no key (default `http://localhost:11434`).

**Code:** `src/frontend` (React + Vite), `src/backend` (Express).

**Limits:** output quality depends on the chosen LLM (temperature 0); live Jira/LLM calls are only verified manually via the Settings test buttons.
