\# 🤖 Multi-Agent Research Assistant



An AI-powered research assistant built with \*\*MCP (Model Context Protocol)\*\*,

\*\*Groq LLaMA 3.3\*\*, and \*\*Tavily Search\*\* that autonomously researches any topic

and generates professional reports.



\## 🏗️ Architecture



\## ⚙️ Tech Stack



\- \*\*LLM:\*\* Groq (LLaMA 3.3 70B) — Free \& Fast

\- \*\*Protocol:\*\* MCP (Model Context Protocol) by Anthropic

\- \*\*Search:\*\* Tavily AI Search API

\- \*\*Language:\*\* Python 3.13



\## 🚀 Setup \& Installation



\### 1. Clone the repository

```bash

git clone https://github.com/YOUR\_USERNAME/MultiAgentResearch.git

cd MultiAgentResearch

```



\### 2. Create virtual environment

```bash

pip install uv

uv venv .venv

.venv\\Scripts\\activate  # Windows

```



\### 3. Install dependencies

```bash

uv pip install -r requirements.txt

```



\### 4. Configure environment

Create a `.env` file:

```env

GROQ\_API\_KEY=your\_groq\_api\_key

TAVILY\_API\_KEY=your\_tavily\_api\_key

MODEL\_NAME=llama-3.3-70b-versatile

MAX\_TOKENS=4096

OUTPUT\_DIR=./outputs

LOG\_DIR=./logs

```



\### 5. Run

```bash

python main.py

```



\## 🔄 How It Works



1\. \*\*Research Agent\*\* breaks topic into search queries

2\. \*\*MCP Search Server\*\* fetches real-time web results via Tavily

3\. \*\*Summarizer Agent\*\* analyzes and synthesizes findings

4\. \*\*Report Agent\*\* writes a professional structured report

5\. \*\*MCP Filesystem Server\*\* saves report to `outputs/reports/`



\## 📁 Project Structure



\## 📄 License

MIT





