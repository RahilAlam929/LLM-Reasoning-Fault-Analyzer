from __future__ import annotations
from pydantic import BaseModel, Field
from typing import List, Optional

class TestCase(BaseModel):
    input: str = ""
    expected_output: Optional[str] = None

class AnalyzeRequest(BaseModel):
    code: str = Field(min_length=1, max_length=50000)
    hypotheses: List[str] = Field(default_factory=list)
    oracle_reason: Optional[str] = None
    tests: List[TestCase] = Field(default_factory=list)
    run_tests: bool = False
    language: str = "python"

class ReasoningFault(BaseModel):
    category: str
    confidence: float
    explanation: str
    evidence: List[str]

class TestResult(BaseModel):
    index: int
    status: str
    expected_output: Optional[str] = None
    actual_output: Optional[str] = None
    stderr: Optional[str] = None
    duration_ms: float

class SuspectLine(BaseModel):
    line: int
    source: str
    reason: str
    confidence: float

class AnalyzeResponse(BaseModel):
    reasoning_fault: ReasoningFault
    test_results: List[TestResult]
    suspect_lines: List[SuspectLine]
    suggestions: List[str]
    limitations: List[str]
