import csv
import io
from pathlib import Path


class CSVService:
    def __init__(self, column_names: list[str], expected_records: int):
        self._column_names = column_names
        self._expected_records = expected_records

    def parse(self, text: str) -> list[list[str]]:
        rows = []
        for row in csv.reader(io.StringIO(text), strict=True):
            if not row or all(not field.strip() for field in row):
                continue
            if len(row) != len(self._column_names):
                raise ValueError(
                    f"Row {len(rows) + 1}: expected {len(self._column_names)} "
                    f"fields, got {len(row)}."
                )
            if row == self._column_names:
                raise ValueError("Unexpected header in generated data.")
            rows.append(row)

        if len(rows) != self._expected_records:
            raise ValueError(
                f"Expected {self._expected_records} rows, got {len(rows)}."
            )
        return rows

    def save(self, text: str, output_path: Path) -> int:
        rows = self.parse(text)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with output_path.open("w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(self._column_names)
            writer.writerows(rows)
        return len(rows)
