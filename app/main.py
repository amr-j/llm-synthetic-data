from openai import OpenAI

from app.config import API_KEY, BASE_URL, EXPECTED_RECORDS, MODEL, OUTPUT_PATH
from app.csv_service import CSVService
from app.llm_service import LLMService
from app.prompts import COLUMN_NAMES, SYSTEM_PROMPT, USER_PROMPT


def main() -> None:
    client = OpenAI(base_url=BASE_URL, api_key=API_KEY)
    llm = LLMService(client, MODEL)
    csv_service = CSVService(COLUMN_NAMES, EXPECTED_RECORDS)

    llm_response = llm.generate(SYSTEM_PROMPT, USER_PROMPT)
    print(llm_response)
    count = csv_service.save(llm_response, OUTPUT_PATH)
    print(f"Saved {count} records to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
