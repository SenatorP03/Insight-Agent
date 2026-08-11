# InsightAgent — AI Research & Knowledge Assistant

InsightAgent is a general-purpose AI assistant built to help businesses and teams **research, understand, and summarize information faster**.

It combines an LLM with web search, conversational memory, and an agent workflow so users can ask questions naturally and get useful, research-backed responses without having to manually search through multiple sources.

## What It Does

* 🔎 **Web Research** — Searches the web when up-to-date information is needed.
* 🧠 **Memory** — Maintains conversation context using SQLite, allowing users to continue a discussion without repeating themselves.
* 🤖 **Agent Workflow** — Uses LangGraph to decide when to reason, search, use a tool, and respond.
* 📊 **Summarization** — Turns research and information into clear, concise responses.
* 💬 **Interactive Interface** — Built with Gradio for a simple conversational experience.
* 🛠️ **Extensible** — Designed to support additional tools such as document analysis, Excel/CSV analysis, SQL, and business intelligence.

## Architecture

```text
        User
         │
         ▼
     Gradio UI
         │
         ▼
   LangGraph Agent
         │
    ┌────┼────┐
    ▼    ▼    ▼
   LLM Tavily SQLite
        Search  Memory
    └────┼────┘
         ▼
 Research-backed
    Response
```

## Technology Stack

| Technology | Purpose                |
| ---------- | ---------------------- |
| Python     | Core application       |
| LangGraph  | Agent orchestration    |
| LangChain  | LLM & tool integration |
| LLM        | Reasoning & responses  |
| Tavily     | Web research           |
| SQLite     | Conversation memory    |
| Gradio     | User interface         |
| GitHub     | Version control        |

## Example Use Cases

**Business Research**

> Research the Nigerian solar energy market and summarize the major trends.

**Competitive Research**

> Compare the major competitors in the Nigerian renewable energy market.

**General Research**

> Explain how battery energy storage systems work and summarize the major technologies.

**Current Information**

> What are the latest developments in AI regulation and how could they affect businesses?

## Development Roadmap

### ✅ Current

* LLM integration
* LangGraph agent workflow
* Web research with Tavily
* SQLite conversational memory
* Gradio interface

### 🚧 Planned

* Document analysis
* Excel/CSV analysis
* Data visualization
* Financial analysis
* Automated research reports
* Multi-source research
* Cloud deployment
* Multi-user support

## Why I Built It

LLMs are powerful, but a chatbot on its own isn't always enough for real-world work.

I built InsightAgent to explore how **AI agents, web research, memory, and tools can work together** to solve practical information and research problems.

The long-term goal is to turn it into a **business research and intelligence copilot** that can work with both external information and an organization's own data.

## Getting Started

### Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/InsightAgent.git
cd InsightAgent
```

### Create a virtual environment

```bash
python -m venv .venv
```

On Windows:

```powershell
.venv\Scripts\activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Configure your API key

Create a `.env` file:

```env
TAVILY_API_KEY=your_tavily_api_key
```

**Never commit your `.env` file or API keys to GitHub.**

### Run the application

```bash
python main.py
```

## Author

**Oluwasegun Adeiye**

Business Intelligence | Data Analytics | AI & Automation

Built as part of my ongoing exploration of AI agents and practical business applications of AI.
