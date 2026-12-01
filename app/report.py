from __future__ import annotations
from .schemas import TestResult, SuspectLine

def build_suggestions(results: list[TestResult], suspects: list[SuspectLine], syntax_error: str | None) -> list[str]:
    tips = []
    if syntax_error:
        tips.append("Fix the parser-reported syntax error before investigating logical behavior.")
    if any(r.status == "failed" for r in results):
        tips.append("Compare expected and actual output for each failing test; reduce the failure to the smallest input.")
    if any(r.status == "timeout" for r in results):
        tips.append("Inspect loop termination and algorithmic complexity for the timed-out case.")
    if suspects:
        tips.append("Review the highlighted loop bounds, comparisons, and return statements; these are candidates, not confirmed bugs.")
    if not tips:
        tips.append("Add tests for normal inputs, boundary values, and invalid inputs to collect stronger diagnostic evidence.")
    tips.append("Capture the agent's plan steps and execution-step logs to improve reasoning-level localization.")
    return tips
