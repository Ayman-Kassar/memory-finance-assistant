import anthropic
import json
import os
from datetime import datetime
from dotenv import load_dotenv
load_dotenv()

client = anthropic.Anthropic()

MEMORY_FILE = "conversation_memory.json"

# STEP 1 — Load existing memory from file
def load_memory():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r") as f:
            return json.load(f)
    return {"conversations": [], "key_facts": []}

# STEP 2 — Save memory to file
def save_memory(memory):
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=2)

# STEP 3 — Add a key fact Claude should always remember
def remember_fact(memory, fact):
    memory["key_facts"].append({
        "fact": fact,
        "timestamp": datetime.now().isoformat()
    })
    save_memory(memory)
    print(f"  💾 Remembered: {fact}")

# STEP 4 — Chat with memory
def chat(question, memory):
    
    # Build context from key facts
    facts_context = ""
    if memory["key_facts"]:
        facts = "\n".join([f"- {f['fact']}" for f in memory["key_facts"]])
        facts_context = f"""
<remembered_facts>
{facts}
</remembered_facts>
"""
    
    # Build context from recent conversations
    recent_context = ""
    if memory["conversations"]:
        recent = memory["conversations"][-3:]  # Last 3 exchanges
        exchanges = "\n".join([
            f"User: {c['question']}\nAssistant: {c['answer']}"
            for c in recent
        ])
        recent_context = f"""
<recent_conversation>
{exchanges}
</recent_conversation>
"""
    
    # Send to Claude with memory context
    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=500,
        temperature=0,
        system="""You are a personal AI finance assistant with memory.
You remember previous conversations and key facts about the user.
Reference previous context naturally when relevant.
Be concise and professional.""",
        messages=[
            {
                "role": "user",
                "content": f"""
{facts_context}
{recent_context}

Current question: {question}
"""
            }
        ]
    )
    
    answer = message.content[0].text
    
    # Save this exchange to memory
    memory["conversations"].append({
        "question": question,
        "answer": answer,
        "timestamp": datetime.now().isoformat()
    })
    save_memory(memory)
    
    return answer

# STEP 5 — Run a conversation across multiple sessions
print("=" * 50)
print("SESSION 1 — First conversation")
print("=" * 50)

memory = load_memory()

# Add some key facts
remember_fact(memory, "User is a Financial Controller at a Swedish manufacturing company")
remember_fact(memory, "Sweden missed revenue budget by 300K SEK in January")
remember_fact(memory, "User prefers concise bullet point answers")

# Ask questions
q1 = "What should I focus on this month?"
print(f"\nQuestion: {q1}")
answer1 = chat(q1, memory)
print(f"Answer: {answer1}")

q2 = "What was our revenue miss?"
print(f"\nQuestion: {q2}")
answer2 = chat(q2, memory)
print(f"Answer: {answer2}")

print("\n" + "=" * 50)
print("SESSION 2 — New session, same memory")
print("=" * 50)

# Reload memory — simulates closing and reopening the app
memory = load_memory()

q3 = "Remind me what we discussed earlier"
print(f"\nQuestion: {q3}")
answer3 = chat(q3, memory)
print(f"Answer: {answer3}")

q4 = "Given my role, what AI tools should I prioritise learning?"
print(f"\nQuestion: {q4}")
answer4 = chat(q4, memory)
print(f"Answer: {answer4}")