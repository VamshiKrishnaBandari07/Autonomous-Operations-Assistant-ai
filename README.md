# OpsFlow AI

A workspace for turning company policies and meeting notes into everyday operations tasks. Search a handbook, review suggested follow-ups, and assign onboarding work from one dashboard.

[Browser demo](frontend/workspace/index.html) · [API answer preview](docs/assistant.png) · [Streamlit and integration guide](docs/streamlit-guide.md) · [License](LICENSE)

![OpsFlow workspace with a policy search box, editable tasks and a weekly activity chart based on sample data](docs/workspace.png)

## Try it in a minute

1. Open [index.html](frontend/workspace/index.html) on GitHub and click **Download raw file**. Open the downloaded HTML in a browser. The dashboard includes its fonts, icons and sample data.
2. Choose **Leave policy**. The assistant retrieves the handbook passage about 25 days of annual leave for full-time employees.
3. Open **Meetings → Extract follow-ups**. Deselect anything you don't want and click **Add selected tasks**. Select a task title to change its owner or due date.
4. Open **Onboarding → Add person** to create a four-task checklist. Complete a task and inspect **Analytics**.

This standalone demo uses keyword search and rule-based meeting extraction. It runs without API keys. Changes are stored in the current browser when local storage is available. Use **Settings → Reset sample workspace** to start over. Use fictional data only.

## Run the FastAPI demo

Use Python 3.12 from the repository root. The first installation requires internet access.

```bash
python -m venv .venv
```

Activate with `source .venv/bin/activate` on macOS or Linux, or `.venv\Scripts\activate.bat` in Windows Command Prompt.

```bash
python -m pip install -r requirements-demo.txt
python run_demo.py
```

Open [the workspace](http://127.0.0.1:8766/workspace) on the same computer. Type **How many annual leave days do employees receive?** and click **Ask backend**. This sends the question to `POST /api/v1/chat`. The API retrieves sample document passages and returns source information. Pressing Enter uses local search instead.

[API explorer](http://127.0.0.1:8766/docs) · [Health check](http://127.0.0.1:8766/api/v1/health)

| Feature | Where it runs |
| --- | --- |
| Tasks, onboarding, activity chart and meeting review | Browser, using sample data and your edits |
| TXT and Markdown imports | Browser storage, searchable locally |
| Ask backend | FastAPI, seeded knowledge base, in-memory retrieval and SQLite |
| Optional LLM and n8n integrations | Separate configuration described in the [integration guide](docs/streamlit-guide.md) |

The launcher binds to loopback, enables demo authentication bypass, and disables OpenAI and n8n. Keep it local. It does not send invitations, provision real accounts or synchronize browser tasks with the API. Sample counts illustrate the UI and are not business results. The original Streamlit client remains available for the wider API workflows.

## Run tests

In the activated environment, run:

```bash
python -m pip install pytest pytest-asyncio pytest-cov
python -m pytest -q
```

The tests exercise API routes, agent behavior, seeded data, onboarding and workspace delivery. For a manual browser check, complete the walkthrough above, refresh the page, and verify the new tasks are still visible.

## Project layout

- [Workspace](frontend/workspace/index.html) contains the standalone responsive interface.
- [Backend](backend) contains FastAPI routes, agents, retrieval and database services.
- [Demo data](demo_data) includes the sample handbook, policies and meeting transcript.
- [Automation](automation/n8n_workflows) includes optional n8n workflows.
- [Tests](tests) contains the pytest suite.

The workspace embeds Inter and Lucide with their license notices. Contributions are welcome through [pull requests](CONTRIBUTING.md).
