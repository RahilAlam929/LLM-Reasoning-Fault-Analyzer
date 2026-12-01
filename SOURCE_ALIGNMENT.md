# Alignment with the supplied presentation

| Presentation concept | MVP implementation |
|---|---|
| Three reasoning granularity levels (backup slide) | `app/reasoning_classifier.py` |
| Hypothesis / plan-step logs | `AnalyzeRequest.hypotheses` |
| Dynamic execution evidence | `app/test_runner.py` (user-provided tests) |
| Code-level candidates | `app/static_analyzer.py` |
| Debugging report | `app/analyzer.py` and `app/report.py` |

The presentation describes a larger oracle-annotated dataset and agent pipeline. Those components are not fabricated here. The dashboard and API are a practical starter implementation, not a reproduction of the reported experimental system.
