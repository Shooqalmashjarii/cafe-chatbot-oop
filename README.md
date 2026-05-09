# ☕ SmartCafe Chatbot

A terminal-based intelligent chatbot that answers questions about a café menu — built with a **regex-based intent detection engine** and a **multi-class agent architecture** in Python.

---

## 📌 Overview

SmartCafe demonstrates how rule-based NLP and object-oriented design can be combined to build a conversational assistant. The system classifies user queries using regular expressions and routes them to the appropriate handler.

---

## 🧠 Architecture

```
User Input
     ↓
ChatBotAgent._parse_question()  ←── Regex Intent Classifier
     ↓
┌────┴──────────────────────────┐
Ingredients  Nutrition  Price  Hours  Menu
     ↓
ResearchAgent  ←── loads from cafe_data.json
     ↓
Formatted Response
```

---

## ✨ Features

- **5 intent categories:** ingredients, nutrition, price, opening hours, menu
- **Regex-based NLP** for flexible natural language understanding
- **JSON-driven data** — menu fully configurable without code changes
- **OOP design** — clean separation between data access (ResearchAgent) and conversation (ChatBotAgent)

---

## 💬 Example Queries

```
"What are the ingredients in espresso?"
"How many calories in a latte?"
"What is the price of cappuccino?"
"What are your opening hours on Friday?"
"Show me the menu"
```

---

## 🛠️ Tech Stack

- **Language:** Python 3
- **Libraries:** `re`, `json` (standard library only)
- **Data:** `cafe_data.json`

---

## 📁 Project Structure

```
smartcafe-chatbot/
├── chatbot code.py     # Main chatbot logic
├── cafe_data.json      # Menu, nutrition, and hours data
└── README.md
```

---

## 🚀 Run

```bash
python "chatbot code.py"
```

---

## 💡 Key Learnings

- Regex-based intent detection and its limitations vs. ML approaches
- Agent pattern design: separating data retrieval from conversation logic
- Building extensible systems — new menu items require zero code changes

---

## 👩‍💻 Author

**Shooq Al Mashjari** — Computer Engineering Student, Khalifa University
[LinkedIn](http://www.linkedin.com/in/shooq-al-mashjari-521b85353)
