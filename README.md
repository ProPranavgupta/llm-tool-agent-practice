# llm-tool-agent-practice

# LLM Tool Calling Practice

A beginner-friendly practice project to understand how **LLMs interact with external tools** before implementing the same concepts using LangGraph.

The project uses **Groq + GPT-OSS-120B** and provides two tools:

- 🧮 Calculator
- 🔎 Web Search using Tavily

## 🧠 What I Learned

This project helped me understand the basic tool-calling flow:

```text
User
 ↓
LLM
 ↓
Tool Call
 ↓
Execute Tool
 ↓
Tool Result
 ↓
LLM
 ↓
Final Answer
```

I also implemented:

- LLM tool calling
- Multiple tool calls
- Tool result handling
- Conversation memory
- Safer calculator using Python AST
- Web search with Tavily
- Manual tool orchestration without LangGraph

## 🛠️ Tech Stack

- Python
- Groq API
- GPT-OSS-120B
- Tavily Search API
- python-dotenv
- AST (Abstract Syntax Tree)

## 📁 Project Structure

```text
llm-tool-agent/
│
├── .venv/
├── main.py
├── llm.py
├── tools.py
├── requirements.txt
└── .env
```

## 🔧 Tools

### Calculator

The calculator evaluates mathematical expressions using Python's `ast` module instead of directly using `eval()`.

Supported operations include:

```text
+
-
*
/
**
%
```

Example:

```text
You: 25 * 40
Assistant: 1000
```

### Web Search

Tavily is used when the LLM needs current or web-based information.

Example:

```text
You: Search for the current price of Bitcoin.
```

The LLM calls the web search tool, receives the results, and then generates the final answer.

## 💾 Memory

The application keeps the conversation history in a `messages` list.

This allows follow-up questions such as:

```text
You: My favorite language is Python.

You: What is my favorite language?
```

The LLM can use the previous conversation to answer the second question.

## 🔄 Tool Calling Flow

For example:

```text
User:
Calculate 25 * 40

        ↓

LLM:
Call calculator("25 * 40")

        ↓

Calculator:
1000

        ↓

LLM:
Generate final answer

        ↓

Assistant:
The answer is 1000.
```

For multiple tools:

```text
User
 ↓
LLM
 ↓
Web Search
 ↓
Search Result
 ↓
LLM
 ↓
Calculator
 ↓
Calculation Result
 ↓
LLM
 ↓
Final Answer
```

## 🚀 Setup

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Run the application:

```bash
python main.py
```

## 🧪 Example Questions

### Calculator

```text
Calculate 25 * 40 + 100
```

```text
Calculate 2 ** 10
```

```text
Calculate (25 + 15) * 2
```

### Web Search

```text
Search for the current price of Bitcoin.
```

### Multiple Tools

```text
Search for the current price of Bitcoin and calculate 10% of it.
```

## 🎯 Purpose of This Project

This is mainly a **learning project**.

The goal was to understand what happens behind the scenes when an LLM uses tools:

```text
LLM → Tool → Result → LLM
```

The next step is to implement the same workflow using **LangGraph**, where the tool-calling flow can be represented using nodes, edges, and state.

## 📌 Next Step

Move from manual orchestration to:

```text
LangGraph
   ↓
State
   ↓
LLM Node
   ↓
Tool Node
   ↓
LLM Node
   ↓
Final Response
```

---

**Built as a hands-on practice project for learning LLM tool calling and agent workflows.**
