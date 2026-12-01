from __future__ import annotations
import ast
from .schemas import SuspectLine

class _Visitor(ast.NodeVisitor):
    def __init__(self):
        self.items = []
    def add(self, node, reason, confidence=0.45):
        self.items.append(SuspectLine(line=getattr(node, "lineno", 1),
            source="python_ast", reason=reason, confidence=confidence))
    def visit_Compare(self, node):
        # Comparisons are not bugs by themselves; surface them as review candidates.
        if any(isinstance(op, (ast.Eq, ast.NotEq, ast.Lt, ast.Gt, ast.LtE, ast.GtE)) for op in node.ops):
            self.add(node, "Review boundary conditions and comparison operators.", 0.35)
        self.generic_visit(node)
    def visit_For(self, node):
        self.add(node, "Review loop bounds and whether all required values are visited.", 0.35)
        self.generic_visit(node)
    def visit_Return(self, node):
        if node.value is None:
            self.add(node, "Review whether this function should return a value.", 0.30)
        self.generic_visit(node)
    def visit_ExceptHandler(self, node):
        if node.type is None:
            self.add(node, "Bare exception handler may hide useful failure information.", 0.40)
        self.generic_visit(node)

def inspect_python(code: str) -> tuple[list[SuspectLine], str | None]:
    try:
        tree = ast.parse(code)
    except SyntaxError as exc:
        line = exc.lineno or 1
        return [SuspectLine(line=line, source="python_parser",
            reason=f"Syntax error: {exc.msg}", confidence=1.0)], f"Syntax error on line {line}: {exc.msg}"
    visitor = _Visitor()
    visitor.visit(tree)
    # Deduplicate line/reason pairs and keep deterministic ordering.
    unique = {(x.line, x.reason): x for x in visitor.items}
    return sorted(unique.values(), key=lambda x: (x.line, -x.confidence)), None
