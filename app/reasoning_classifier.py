from __future__ import annotations
from .schemas import ReasoningFault

PROMPT_TERMS = ("misunderstood", "misinterpret", "wrong problem", "misses the requirement",
                "does not understand", "incorrectly understood", "prompt")
PLAN_TERMS = ("plan step", "planning", "algorithm", "edge case", "approach", "design")
EXEC_TERMS = ("executing step", "implementation", "implemented", "code bug", "runtime",
              "off-by-one", "variable", "return statement")

def classify_reasoning(hypotheses: list[str], oracle_reason: str | None = None) -> ReasoningFault:
    """Transparent lexical baseline. It is not an LLM and should be evaluated before research use."""
    text = "\n".join(hypotheses)
    reason = oracle_reason or ""
    combined = (text + "\n" + reason).lower()
    evidence: list[str] = []

    # Explicit phase labels in agent logs take priority when present.
    if any(term in combined for term in PROMPT_TERMS) or (
        "planning task" in combined and any(x in reason.lower() for x in ("misunderstood", "wrong requirement"))
    ):
        category, confidence = "Prompt-Understanding", 0.68
        explanation = "The available text suggests the task itself or a core requirement was misunderstood."
        evidence = [x for x in hypotheses if any(t in x.lower() for t in PROMPT_TERMS)][:3]
    elif any(term in combined for term in PLAN_TERMS) and any(
        term in reason.lower() for term in ("edge case", "algorithm", "plan", "approach", "design", "logic")
    ):
        category, confidence = "Planning-Phase", 0.65
        explanation = "The evidence points to a flawed or incomplete plan step rather than only a coding mistake."
        evidence = [x for x in hypotheses if any(t in x.lower() for t in PLAN_TERMS)][:3]
    elif any(term in combined for term in EXEC_TERMS) or hypotheses:
        category, confidence = "Execution-Phase", 0.55
        explanation = "The log contains implementation/execution evidence; this is a provisional baseline classification."
        evidence = [x for x in hypotheses if any(t in x.lower() for t in EXEC_TERMS)][:3]
    else:
        category, confidence = "Insufficient-Evidence", 0.0
        explanation = "Not enough reasoning-log evidence to assign one of the three fault levels."
    if not evidence and oracle_reason:
        evidence = [oracle_reason]
    return ReasoningFault(category=category, confidence=confidence,
                          explanation=explanation, evidence=evidence)
