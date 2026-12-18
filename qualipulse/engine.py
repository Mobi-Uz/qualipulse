from typing import Any, Dict, List, Optional

class QualityReport:
    def __init__(self, total_rows: int, score: float, anomalies: List[str], metrics: Dict[str, Any]):
        self.total_rows = total_rows
        self.score = score
        self.anomalies = anomalies
        self.metrics = metrics

    def to_dict(self) -> Dict[str, Any]:
        return {
            "total_rows": self.total_rows,
            "score": self.score,
            "anomalies": self.anomalies,
            "metrics": self.metrics
        }

class QualityEngine:
    def __init__(self, data: List[Dict[str, Any]]):
        if not isinstance(data, list):
            raise TypeError("Data must be a list of dictionaries")
        self.data = data

    def evaluate(self) -> QualityReport:
        total_rows = len(self.data)
        if total_rows == 0:
            return QualityReport(0, 0.0, ["Dataset is empty"], {})

        fields = set()
        for row in self.data:
            fields.update(row.keys())

        metrics = {}
        anomalies = []
        total_score = 0.0

        for field in fields:
            values = [row.get(field) for row in self.data]
            non_nulls = [v for v in values if v is not None]
            completeness = len(non_nulls) / total_rows
            uniqueness = len(set(non_nulls)) / len(non_nulls) if non_nulls else 0.0
            
            field_score = (completeness * 0.6) + (uniqueness * 0.4)
            total_score += field_score

            metrics[field] = {
                "completeness": completeness,
                "uniqueness": uniqueness,
                "field_score": field_score
            }

            if completeness < 0.5:
                anomalies.append(f"Field '{field}' has low completeness: {completeness:.2f}")

        overall_score = round((total_score / len(fields)) * 100, 2)

        return QualityReport(
            total_rows=total_rows,
            score=overall_score,
            anomalies=anomalies,
            metrics=metrics
        )
