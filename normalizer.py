
import json
import re

def extract_skills(text: str):
    if not isinstance(text, str) or not text.strip():
        return []

    with open("data/taxonomy.json", "r") as file:
        taxonomy = json.load(file)

    found = []

    for canonical, aliases in taxonomy.items():
        for term in [canonical] + aliases:
            pattern = r"(?<!\w)" + re.escape(term) + r"(?!\w)"
            if re.search(pattern, text, re.IGNORECASE):
                found.append(canonical)
                break

    return sorted(set(found))
