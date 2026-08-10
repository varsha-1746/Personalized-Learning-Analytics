import csv
import os


def get_data_path() -> str:
    return os.path.join(os.path.dirname(__file__), "..", "data", "student_data.csv")


def load_student_data() -> list[dict]:
    path = get_data_path()

    with open(path, newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))
