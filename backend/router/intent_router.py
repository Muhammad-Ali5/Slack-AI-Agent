from llm.gemini_client import ask_gemini


def detect_intent(query: str) -> str:
    """
    Detect which specialized agent should handle the user's request.

    Possible outputs:
    - education
    - career
    - health
    - environment
    - accessibility
    """

    prompt = f"""
You are an Intent Classification AI.

Your job is to classify the user's request into ONLY ONE category.

Categories:

1. education
   Learning, studying, programming, AI, mathematics, science,
   homework, assignments, tutorials, books.

2. career
   Resume, CV, jobs, interviews, internships,
   LinkedIn, freelancing, skills.

3. health
   General health information,
   fitness,
   nutrition,
   exercise,
   healthy lifestyle.

4. environment
   Climate,
   pollution,
   recycling,
   sustainability,
   renewable energy,
   environment protection.

5. accessibility
   Simplifying documents,
   translating difficult language,
   accessibility support,
   disabilities,
   easy reading,
   screen reader help.

Rules:

Return ONLY ONE WORD.

education
career
health
environment
accessibility

User message:

{query}
"""

    intent = ask_gemini(prompt)

    intent = intent.strip().lower()

    allowed = [
        "education",
        "career",
        "health",
        "environment",
        "accessibility"
    ]

    if intent in allowed:
        return intent

    return "education"