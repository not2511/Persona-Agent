import json
from persona import detect_persona
from retriever import SimpleRetriever
from responder import generate_response
import os
from datetime import datetime, timezone
from escalation import should_escalate, generate_handoff_summary

with open("kb/company_faq.txt", "r") as f:
    docs = f.read().split("\n\n")

retriever = SimpleRetriever(docs)


def run_agent(user_input):

    # 1. Persona Detection
    persona_data = detect_persona(user_input)

    # 2. Retrieve Knowledge Base Context
    retrieved_chunks = retriever.retrieve(user_input)

    # 3. Generate Persona-Adaptive Response
    response = generate_response(
        user_input=user_input,
        persona=persona_data["persona"],
        retrieved_chunks=retrieved_chunks
    )

    # 4. Escalation Decision
    escalate = should_escalate(persona_data, user_input)

    # 5. Generate Handoff Summary if Escalated
    handoff_summary = None
    if escalate:
        handoff_summary = generate_handoff_summary(
            user_input=user_input,
            persona_data=persona_data,
            retrieved_chunks=retrieved_chunks,
            response=response
        )

    # 6. Structured Output
    output = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "user_input": user_input,
        "persona_detected": persona_data,
        "retrieved_chunks": retrieved_chunks,
        "response": response,
        "escalated": escalate,
        "handoff_summary": handoff_summary
    }

    # Print nicely in terminal
    print("\n===== AGENT OUTPUT =====")
    print(json.dumps(output, indent=2))
    print("========================\n")

    # 7. Save to demo_outputs folder
    os.makedirs("demo_outputs", exist_ok=True)

    filename = f"demo_outputs/demo_{datetime.now(timezone.utc).strftime('%Y%m%d_%H%M%S')}.json"

    with open(filename, "w") as f:
        json.dump(output, f, indent=2)

    print(f"Saved to {filename}\n")

    return output

if __name__ == "__main__":
    user_text = input("User: ")
    run_agent(user_text)
    