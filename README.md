# Memory Finance Assistant

An AI finance assistant that remembers context across sessions.
Close it and reopen it — it picks up exactly where you left off.

## 🎯 Business Problem
Standard AI chatbots forget everything when you close the window.
A finance assistant that remembers your company, your role, your 
previous questions, and your key financial facts is dramatically 
more useful than one that starts fresh every time.

## 🧠 How Memory Works

**Key Facts** — always remembered
Specific facts you want Claude to always know:
- Your role and company
- Key financial results
- Ongoing issues and decisions

**Conversation History** — last 3 exchanges
Recent context so Claude can answer follow-up questions naturally.

**JSON Storage** — persists between sessions
Everything saved to `conversation_memory.json`.
Reload the app tomorrow — Claude has full context.

## 📊 Example
Session 1 — Monday:
User: "What should I focus on this month?"
Claude: [answers based on Sweden missing 300K SEK budget]
Session 2 — Thursday:
User: "Remind me what we discussed earlier"
Claude: "We discussed Sweden's January miss of 300K SEK (-6.7%)
and identified cost overrun as the primary concern..."
## 💡 Key Concept
This is how enterprise AI assistants work — not magic, just 
structured persistence. Load facts → send as context → save response.
The same pattern powers ChatGPT memory, Copilot context, and 
every serious AI assistant in production.

## 🛠️ Tools
- Claude Sonnet API (Anthropic)
- Python 3.12
- JSON for storage
- python-dotenv

## 🚀 How to Run
```bash
git clone https://github.com/Ayman-Kassar/memory-finance-assistant
cd memory-finance-assistant
pip install anthropic python-dotenv
cp .env.example .env  # add your ANTHROPIC_API_KEY
python memory.py
```

## 📁 Output
Generates `conversation_memory.json` — your persistent memory file.
Edit it directly to add or remove facts. Delete it to reset.

## 💼 Portfolio Context
Demonstrates persistent AI memory — a critical component of 
production finance AI assistants. Shows understanding of how 
context management works at the API level.
Built by a 15+ year FP&A professional.
