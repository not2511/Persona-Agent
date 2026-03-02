import json
from config import client, MODEL

def detect_persona(user_input: str):

    prompt = f"""
You are a persona classifier.

Classify the user into one of:
1. TECHNICAL_EXPERT
2. FRUSTRATED_USER
3. BUSINESS_EXECUTIVE

Return JSON only:
{{
  "persona": "...",
  "confidence": 0-1,
  "reason": "short explanation"
}}

User message:
{user_input}
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    return json.loads(response.choices[0].message.content)