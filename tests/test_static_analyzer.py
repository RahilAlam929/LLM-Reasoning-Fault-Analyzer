from app.static_analyzer import inspect_python

def test_syntax_error_is_reported():
    suspects, error = inspect_python("def broken(:")
    assert error and suspects[0].source == "python_parser"

def test_loop_is_candidate():
    suspects, error = inspect_python("for i in range(10):\n    print(i)")
    assert error is None
    assert any("loop bounds" in s.reason for s in suspects)
