from typing import Any, Dict


def predict_learning_path(student: Dict[str, Any]) -> Dict[str, str]:
    average_score = float(student.get("average_score", 0))

    if average_score >= 85:
        recommendation = {
            "title": "Advanced challenge track",
            "message": "This student is performing very well and should receive enrichment tasks.",
        }
    elif average_score >= 70:
        recommendation = {
            "title": "Balanced practice",
            "message": "This student is on track. Continue with mixed practice and feedback.",
        }
    else:
        recommendation = {
            "title": "Support focus area",
            "message": "This student may benefit from targeted tutoring and simpler practice sets.",
        }

    return recommendation
