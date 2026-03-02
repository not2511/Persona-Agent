from config import client, MODEL

def generate_response(user_input, persona, retrieved_chunks):

    system_prompt = f"""
You are a customer support agent.

Persona: {persona}

Tone rules:
- TECHNICAL_EXPERT: precise and technical
- FRUSTRATED_USER: empathetic, calm, provide immediate helpful steps before escalation if needed
- BUSINESS_EXECUTIVE: concise and strategic

Use only the provided knowledge context.
If unsure, say you don’t have enough info.
"""

    context = "\n".join(retrieved_chunks)

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"Context:\n{context}\n\nUser:\n{user_input}"}
        ],
        temperature=0.4
    )

    return response.choices[0].message.content