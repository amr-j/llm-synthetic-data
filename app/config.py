from pathlib import Path

BASE_URL = "http://127.0.0.1:8080/v1"
API_KEY = "sk-no-key-required"
MODEL = "/zip/Ministral-3-3B-Instruct-2512-Q4_K_M.gguf"
EXPECTED_RECORDS = 10
OUTPUT_PATH = Path(__file__).resolve().parent.parent / "data" / "synthetic_data.csv"
