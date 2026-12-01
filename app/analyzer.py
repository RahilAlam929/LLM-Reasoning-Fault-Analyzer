from __future__ import annotations
from .schemas import AnalyzeRequest, AnalyzeResponse
from .reasoning_classifier import classify_reasoning
from .static_analyzer import inspect_python
from .test_runner import run_tests
from .report import build_suggestions

def analyze(request: AnalyzeRequest) -> AnalyzeResponse:
    fault = classify_reasoning(request.hypotheses, request.oracle_reason)
    suspects, syntax_error = inspect_python(request.code) if request.language.lower() == "python" else ([], None)
    results = run_tests(request.code, request.tests) if request.run_tests and request.language.lower() == "python" else []
    # A failing test adds a concrete, but not necessarily exact, implementation clue.
    if any(r.status == "failed" for r in results) and not any(s.source == "test_runner" for s in suspects):
        suspects.append(__import__("app.schemas", fromlist=["SuspectLine"]).SuspectLine(
            line=1, source="test_runner", reason="At least one supplied test produced unexpected output; inspect the relevant execution path.",
            confidence=0.50))
    limitations = [
        "Reasoning classification is a transparent keyword baseline, not an LLM oracle.",
        "AST findings are review candidates and do not prove a defect.",
        "Test results depend on the quality and coverage of user-supplied tests.",
        "Execution uses a local subprocess with a timeout, not an isolated security sandbox.",
        "No benchmark accuracy or research metric is claimed by this MVP."
    ]
    return AnalyzeResponse(reasoning_fault=fault, test_results=results, suspect_lines=suspects,
        suggestions=build_suggestions(results, suspects, syntax_error), limitations=limitations)
