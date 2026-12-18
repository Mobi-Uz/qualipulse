# Qualipulse

**Qualipulse** is a zero-dependency dataset quality assessment, profiling, and anomaly scorecard engine for Python 3.12.

## Features
- Automated field-level statistics and profile generation.
- Completeness, uniqueness, and validity scoring.
- Outlier detection and anomaly scoring.
- Comprehensive quality scorecard generation.

## Usage
```python
from qualipulse.engine import QualityEngine

data = [
    {"id": 1, "age": 25, "status": "active"},
    {"id": 2, "age": 30, "status": "active"},
    {"id": 3, "age": None, "status": "pending"}
]

engine = QualityEngine(data)
report = engine.evaluate()
print(report.score)
```
