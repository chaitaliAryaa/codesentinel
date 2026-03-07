# 🛡️ CodeSentinel — Autonomous AI Code Quality Guardian

> A multi-agent AI system built with **Google ADK** that autonomously analyzes any codebase for security vulnerabilities, code smells, documentation gaps, missing tests, and tech debt.

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Google ADK](https://img.shields.io/badge/Google-ADK-orange)
![Gemini](https://img.shields.io/badge/Gemini-2.0--flash-green)

---

## 🤖 What It Does

5 specialized AI sub-agents working together:

| Agent | Job |
|-------|-----|
| 🔍 ReviewAgent | Detects code smells, dead code, complexity |
| 🔐 SecurityAgent | Finds hardcoded secrets, SQL injection, weak crypto |
| 📄 DocAgent | Generates missing docstrings and README |
| 🧪 TestAgent | Suggests and generates pytest unit tests |
| 📊 DebtTracker | Scores tech debt 0-100 and tracks over time |

---

## ⚡ Quickstart

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/codesentinel.git
cd codesentinel
```

### 2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate
# Windows: venv\\Scripts\\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Add your API key
```bash
cp .env.example .env
# Edit .env and add your GOOGLE_API_KEY from https://aistudio.google.com
```

### 5. Run it
```bash
python main.py --path ./tests/sample_code
```

---

## 🛠️ Tech Stack
- Google ADK — Multi-agent orchestration
- Gemini 2.0 Flash — LLM backbone
- Bandit — Python security scanner
- Radon — Cyclomatic complexity metrics
- TinyDB — Local debt history storage
- Rich — Terminal output

---

## 📁 Project Structure
```
codesentinel/
├── main.py
├── agents/
│   ├── orchestrator.py
│   ├── review_agent.py
│   ├── security_agent.py
│   ├── doc_agent.py
│   ├── test_agent.py
│   └── debt_tracker_agent.py
├── tools/
│   ├── file_tools.py
│   ├── git_tools.py
│   ├── analysis_tools.py
│   └── storage_tools.py
└── tests/
    └── sample_code/
```

---

## 🔑 Environment Variables
```
GOOGLE_API_KEY=your_gemini_api_key_here
```
Get a free key at https://aistudio.google.com

---

⭐ Star this repo if you found it useful!
