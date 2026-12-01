from __future__ import annotations
import subprocess, sys, tempfile, time
from pathlib import Path
from .schemas import TestCase, TestResult

def run_tests(code: str, tests: list[TestCase], timeout_seconds: float = 2.0) -> list[TestResult]:
    """Run local Python snippets with a timeout. This is NOT a security sandbox."""
    results = []
    with tempfile.TemporaryDirectory(prefix="faultloc-") as tmp:
        script = Path(tmp) / "candidate.py"
        script.write_text(code, encoding="utf-8")
        for index, case in enumerate(tests, start=1):
            start = time.perf_counter()
            try:
                proc = subprocess.run([sys.executable, str(script)], input=case.input,
                    text=True, capture_output=True, timeout=timeout_seconds, cwd=tmp)
                elapsed = (time.perf_counter() - start) * 1000
                actual = proc.stdout.strip()
                if proc.returncode != 0:
                    status = "error"
                elif case.expected_output is None:
                    status = "executed"
                elif actual == case.expected_output.strip():
                    status = "passed"
                else:
                    status = "failed"
                results.append(TestResult(index=index, status=status,
                    expected_output=case.expected_output, actual_output=actual,
                    stderr=proc.stderr[-2000:] or None, duration_ms=round(elapsed, 2)))
            except subprocess.TimeoutExpired:
                elapsed = (time.perf_counter() - start) * 1000
                results.append(TestResult(index=index, status="timeout",
                    expected_output=case.expected_output, duration_ms=round(elapsed, 2)))
    return results
