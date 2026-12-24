# 🔬 AI Research Assistant

An AI-powered multi-agent research assistant built using **Python, LangGraph, LangChain, Groq LLM, and Streamlit**.

The system uses a **parallel agent workflow** where multiple AI analysts independently research a given topic. Their findings are then combined to generate a comprehensive research report.

## 🚀 Project Overview

The AI Research Assistant works like an intelligent research team. Instead of relying on a single AI agent, it distributes research tasks among three specialized agents that execute simultaneously.

The results are collected, compiled, and transformed into a final research report.

## 🏗️ Workflow Architecture

```text
             User Research Topic
                     |
                  START
                     |
          Parallel Execution
           /        |        \
          /         |         \
         v          v          v
   Research      Trend     Application
   Analyst      Analyst      Analyst
         \          |          /
          \         |         /
           v        v        v
              Research
              Compiler
                  |
                  v
          Final Report
             Generator
                  |
                  v
                  END
```

## 🤖 AI Agent Team

### 1. Research Analyst
- Explores fundamental concepts and background.
- Analyzes technical details.
- Identifies benefits and limitations.

### 2. Trend Analyst
- Studies industry developments.
- Identifies current trends.
- Explores future opportunities and directions.

### 3. Application Analyst
- Identifies real-world applications.
- Explores industry use cases.
- Analyzes practical business value.

### 4. Research Compiler
- Collects findings from all three analysts.
- Combines and organizes research information.

### 5. Final Report Generator
- Generates a comprehensive research report.
- Structures the research into readable sections.
- Provides a downloadable Markdown report.

## ⚡ Key Features

- Multi-agent AI research system.
- Parallel execution using LangGraph.
- Specialized AI research analysts.
- Automated research compilation.
- AI-generated final research reports.
- Interactive Streamlit interface.
- Downloadable Markdown reports.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangGraph | Multi-agent workflow orchestration |
| LangChain | LLM integration |
| Groq | LLM inference |
| Streamlit | Interactive frontend |

## 📂 Project Structure

```text
ai-research-assistant/
│
├── main.py
├── app.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

*Note: Update this structure to match the actual files and folders in the repository.*

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/piyush5700/ai-research-assistant.git
cd ai-research-assistant
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Mac/Linux**
```bash
source .venv/bin/activate
```

**Windows**
```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Key

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

Never share or upload your API key.

### 5. Run the application

```bash
streamlit run app.py
```

## 🔄 How It Works

1. The user enters a research topic.
2. LangGraph distributes the research tasks among three specialized agents.
3. All three agents execute in parallel.
4. The Research Compiler combines their findings.
5. The Final Report Generator creates the complete research report.
6. The user can view and download the generated report.

## 🎯 Learning Outcomes

- Understanding multi-agent AI architectures.
- Implementing parallel workflows with LangGraph.
- Building state-based AI workflows.
- Integrating LLMs using LangChain and Groq.
- Developing interactive AI applications using Streamlit.

## 👨‍💻 Author

**Piyush**

Aspiring AI Engineer | Generative AI | Agentic AI | LangGraph | Python

---

⭐ If you find this project interesting, consider giving the repository a star!
