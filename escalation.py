import json
from unittest import result
from config import client, MODEL
def should_escalate(persona_data, user_input):

    persona = persona_data["persona"]
    confidence = persona_data["confidence"]

    if "human" in user_input.lower():
        return True

    if persona == "FRUSTRATED_USER" and confidence > 0.7:
        if any(word in user_input.lower() for word in ["ridiculous", "angry", "done"]):
            return True

    if confidence < 0.4:
        return True

    return False

def generate_handoff_summary(user_input, persona_data, retrieved_chunks, response):

    prompt = f"""
You are preparing a structured handoff summary for a human support agent.

Customer Persona: {persona_data["persona"]}
Confidence: {persona_data["confidence"]}

User Message:
{user_input}

Agent Response:
{response}

Retrieved Knowledge Context:
{retrieved_chunks}

Return JSON only:
{{
  "issue_summary": "...",
  "attempted_resolution": "...",
  "customer_emotional_state": "...",
  "priority": "LOW | MEDIUM | HIGH"
}}
"""

    result = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    try:
        return json.loads(result.choices[0].message.content)
    except:
        return {
        "error": "Failed to parse handoff summary",
        "raw_output": result.choices[0].message.content
    }