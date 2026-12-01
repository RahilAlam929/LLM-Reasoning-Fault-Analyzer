# AI Fault Localization System

A research-oriented MVP for analyzing reasoning and implementation faults in LLM-generated code.

The project follows the three-level taxonomy described in the supplied challenge presentation:
1. **Prompt-Understanding** — the overall interpretation or plan misses the task.
2. **Planning-Phase** — the broad plan is reasonable, but a specific plan step is flawed or misses an edge case.
3. **Execution-Phase** — the intended plan is reasonable, but the implementation does not correctly realize it.

It combines:
- A rule-based reasoning-log classifier (transparent baseline; not an LLM claim).
- Python AST inspection for suspicious constructs.
- Optional execution against user-provided test cases in a time-limited subprocess.
- A line-oriented diagnostic report with evidence and suggested next steps.
- A small browser dashboard and FastAPI API.

> **Important:** This is an educational/research MVP, not a reproduction of the paper's reported experiments or dataset. It does not include APPS-Failure-DB, an oracle model, model training, or validated benchmark results. Do not run untrusted code on a machine containing sensitive data. The subprocess timeout is not a security sandbox.

## Quick start

Python 3.10+ recommended.

```bash
cd llm-fault-localization
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000

API docs: http://127.0.0.1:8000/docs

## API

`POST /analyze` accepts JSON:

```json
{
  "code": "def add(a, b):\n    return a - b\n",
  "hypotheses": [
    "Planning task: add two integers",
    "Plan Step: Read two values",
    "Executing step: return the sum"
  ],
  "tests": [
    {"input": "2 3\n", "expected_output": "5"}
  ],
  "run_tests": true
}
```

The response includes:
- `reasoning_fault`: predicted category and explanation
- `test_results`: pass/fail/timeout/error details
- `suspect_lines`: AST and test-evidence-based line candidates
- `suggestions`: actionable debugging suggestions
- `limitations`: caveats about the baseline

Other endpoints:
- `GET /health`
- `GET /sample`
- `GET /docs`

## Project layout

```text
app/
  main.py                 FastAPI application
  schemas.py              Request/response models
  analyzer.py             Orchestrates diagnosis
  reasoning_classifier.py Three-level baseline classifier
  static_analyzer.py      Python AST inspection
  test_runner.py          Time-limited test execution
  report.py               Evidence and suggestions
  static/
    index.html
    styles.css
    app.js
tests/
  test_classifier.py
  test_static_analyzer.py
  test_api.py
samples/
  buggy_sum.py
  sample_request.json
```

## GitHub upload

Create a new repository, then from this folder:

```bash
git init
git add .
git commit -m "Initial AI fault localization system"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
git push -u origin main
```

## Research integrity

The supplied presentation reports its own dataset and evaluation results. Those figures are **not** results of this implementation and must not be attributed to this repository. Run a documented evaluation on a suitable labelled dataset before reporting precision, recall, F1, RCIR, or ALD.
