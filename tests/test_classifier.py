from app.reasoning_classifier import classify_reasoning

def test_execution_classification():
    result = classify_reasoning(["Executing step: implement return statement"])
    assert result.category == "Execution-Phase"

def test_planning_classification():
    result = classify_reasoning(["Plan Step: choose algorithm"], "The algorithm misses an edge case")
    assert result.category == "Planning-Phase"

def test_insufficient_evidence():
    result = classify_reasoning([])
    assert result.category == "Insufficient-Evidence"
