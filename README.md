# VS Code Copilot Skills: API Development + Code Analysis

This starter repository contains two GitHub Copilot Agent Skills:

1. `python-api-development` — build and test Python REST APIs with FastAPI.
2. `code-analysis` — perform evidence-based, read-only code reviews.

## Requirements

- Visual Studio Code
- Git
- GitHub Copilot extension and access to Copilot Chat
- Python 3.10+ (needed only for the included demo API)

## Folder structure

```text
copilot-skills-project/
├── .github/
│   └── skills/
│       ├── python-api-development/
│       │   └── SKILL.md
│       └── code-analysis/
│           └── SKILL.md
├── demo-api/
│   ├── main.py
│   ├── requirements.txt
│   └── test_main.py
└── README.md
```

## Open in VS Code

1. Extract this ZIP file.
2. In VS Code, choose **File → Open Folder**.
3. Select the extracted `copilot-skills-project` folder.
4. Open Copilot Chat and switch to **Agent** mode.
5. If the skills do not appear immediately, reload the VS Code window and start a new chat.
6. In Copilot Chat, type `/` and look for the skill names. You can also ask Copilot to use a skill by name.

> Skill discovery depends on your VS Code and GitHub Copilot versions and settings. The skill files are placed in the workspace-level `.github/skills/` directory.

## Test Skill 1: API Development

In Copilot Chat, ask:

```text
Use the python-api-development skill. Inspect demo-api and add a
GET /health endpoint with a response model and tests. Run the tests
and report the exact result. Do not change unrelated files.
```

You can also ask it to build a small CRUD API in a separate folder.

## Test Skill 2: Code Analysis

In Copilot Chat, ask:

```text
Use the code-analysis skill to review demo-api. Keep the review
read-only. Identify correctness, security, performance, and
maintainability issues. Give file and line references where possible.
Do not modify any files.
```

## Run the included demo API manually

Open a terminal at the project root:

```bash
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**
```powershell
.venv\\Scripts\\Activate.ps1
```

**macOS/Linux**
```bash
source .venv/bin/activate
```

Install and run:

```bash
pip install -r demo-api/requirements.txt
uvicorn demo-api.main:app --reload
```

Open `http://127.0.0.1:8000/docs` to view the interactive API documentation.

Run tests:

```bash
pytest demo-api/test_main.py
```

## Add the skills to an existing cloned repository

Copy the `.github/skills/` directory from this project into the root of your cloned repository. Keep any existing `.github` files and merge folders rather than replacing them.

Then verify both skills in Copilot Chat before committing:

```bash
git status
git add .github/skills/
git commit -m "Add API development and code analysis skills"
git push
```

Only push if you have permission to update the target repository.
