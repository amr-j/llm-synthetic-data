COLUMN_NAMES = ["name", "region", "variety", "rating", "notes"]

SYSTEM_PROMPT = """
You are a synthetic data generator.
Return only valid CSV rows.
Do not include headers, markdown or explanations.
Generate exactly 10 fictional records.
"""

USER_PROMPT = """
Given the following CSV data:

name,region,variety,rating,notes
"Reserve Shiraz 2004","Barossa Valley","Red Wine",96.0,"Rich and full-bodied."
"Vineyard Cappella 2007","Napa Valley","Red Wine",96.0,"Elegant with fine tannins."
"Vineyard Cappella 2010","Napa Valley","Red Wine",98.0,"Complex and balanced."

Generate 10 new synthetic records following the same structure.
"""
