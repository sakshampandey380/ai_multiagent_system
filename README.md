# AstraFlow Multi-Agent Studio

FastAPI-based multi-agent automation system with:

- Signup and login flow
- Animated journey landing screen
- Dashboard with profile dock and activity history
- Research agent with trend scoring
- Writing agent for blogs, scripts, essays, and bullet summaries
- Social media agent for idea generation and post drafting
- Email agent for summaries plus four reply options

## Run locally

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Start the app:

```bash
uvicorn app.main:app --reload
```

3. Open:

```text
http://127.0.0.1:8000
```

## Database

- The app tries your local MySQL database first using `mysql+pymysql://root:@127.0.0.1/ai_multiagent_system`
- If that is unavailable, it falls back automatically to a local SQLite database

Override with:

```text
DATABASE_URL=...
```

## Optional AI provider

You can plug in a compatible chat endpoint with:

```text
LLM_API_URL=...
LLM_API_KEY=...
LLM_MODEL=...
```

Without those values, the app uses safe built-in fallback generation so the full product still works.
