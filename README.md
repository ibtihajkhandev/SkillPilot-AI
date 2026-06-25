# ✈️ SkillPilot — AI Career Navigator

> A multi-agent AI system that analyzes your resume, identifies skill gaps against a target career role, and generates a personalized career transition roadmap — all powered by **Google Gemini**.

Built with **Streamlit**, **Google Gemini API**, and **Pydantic** for structured AI outputs.

---

## 🎯 What It Does

Upload your PDF resume and specify your target career goal. SkillPilot orchestrates **four specialized AI agents** in sequence to produce a comprehensive career transition report:

| Step | Agent | Output |
|------|-------|--------|
| 1️⃣ | **Resume Parsing** | Extracts your structured profile from the PDF |
| 2️⃣ | **Skill Gap Analysis** | Compares your skills against the target role |
| 3️⃣ | **Roadmap Generation** | Creates a step-by-step learning path with portfolio projects |
| 4️⃣ | **Executive Synthesis** | Produces an actionable summary with immediate next steps |

---

## 🏗️ Architecture

The system follows a **sequential agent pipeline**, where each agent's output feeds into the next:

```
┌─────────────────────────────────────────────────────┐
│                  Streamlit UI (app.py)               │
│        User Input → Orchestration → Report Display   │
└──────────┬────────────────────────────────┬──────────┘
           │                                │
    ┌──────▼──────┐                  ┌──────▼──────┐
    │  Security   │                  │  UI Styles  │
    │ Guardrails  │                  │  (Premium)  │
    └──────┬──────┘                  └─────────────┘
           │
    ┌──────▼──────────────────────────────────────────┐
    │             Agent Pipeline (Sequential)          │
    │                                                  │
    │  ┌──────────────┐    ┌───────────────────────┐   │
    │  │ Resume Agent  │───▶│  Skill Analysis Agent │   │
    │  │  (PDF → JSON) │    │  (Gap Identification) │   │
    │  └──────────────┘    └───────────┬───────────┘   │
    │                                  │               │
    │  ┌──────────────────┐   ┌────────▼───────────┐   │
    │  │ Final Report Agent│◀──│Career Planning Agent│  │
    │  │  (Executive Brief)│   │(Roadmap + Projects) │  │
    │  └──────────────────┘   └────────────────────┘   │
    └──────────────────────────────────────────────────┘
```

### Agent Details

| Agent | File | Role | Model |
|-------|------|------|-------|
| `ResumeAgent` | `agents/resume_agent.py` | Extracts structured profile from PDF resumes | Gemini 2.5 Flash |
| `SkillAnalysisAgent` | `agents/skill_agent.py` | Performs skill gap analysis against the target role | Gemini 2.5 Flash |
| `CareerPlanningAgent` | `agents/career_agent.py` | Generates learning milestones and portfolio projects | Gemini 2.5 Flash |
| `FinalReportAgent` | `agents/report_agent.py` | Synthesizes an executive career transition report | Gemini 2.5 Flash |

---

## 📁 Project Structure

```
capstone_project/
├── app.py                    # Main Streamlit application & orchestrator
├── requirements.txt          # Python dependencies
├── .env.example              # Environment variable template
├── .env                      # Your actual API key (not committed)
│
├── agents/                   # Multi-agent system
│   ├── __init__.py
│   ├── resume_agent.py       # PDF resume parser agent
│   ├── skill_agent.py        # Skill gap analysis agent
│   ├── career_agent.py       # Career roadmap generator agent
│   └── report_agent.py       # Final executive report agent
│
├── tools/                    # Shared tools & utilities
│   ├── __init__.py
│   ├── mcp_tools.py          # PDF reader & Gemini-based resume parser tool
│   └── schema_cleaner.py     # Pydantic-to-Gemini JSON schema sanitizer
│
├── security/                 # Input validation & safety
│   ├── __init__.py
│   └── guardrails.py         # File validation, XSS sanitization, prompt injection detection
│
├── ui/                       # Frontend styling
│   ├── __init__.py
│   └── styles.py             # Premium dark-mode CSS theme
│
└── mcp/                      # MCP integration (extensibility layer)
    └── __init__.py
```

---

## 🚀 Getting Started

### Prerequisites

- Python **3.10+**
- A **Google Gemini API key** — [Get one from Google AI Studio](https://aistudio.google.com/)

### Installation

**1. Clone the repository**
```bash
git clone <repository-url>
cd capstone_project
```

**2. Create and activate a virtual environment**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Configure your API key**
```bash
cp .env.example .env
```
Open `.env` and set your key:
```
GOOGLE_API_KEY="your-api-key-here"
```

### Run the App

```bash
streamlit run app.py
```

The app will open at **http://localhost:8501**.

---

## 🖥️ Usage

1. Enter your **Target Career Goal** (e.g., *"Senior Machine Learning Engineer"*)
2. Set your **Years of Experience**
3. Upload your **Resume** as a PDF (max 5 MB)
4. Click **🚀 Analyze & Generate Roadmap**

The system will run all four agents and display:

- **Candidate Profile** — parsed name, email, summary, and experience
- **Executive Synthesis** — high-level transition assessment with immediate action steps
- **Skill Gap Analysis** — compatibility score, matching skills, and missing skills
- **Career Roadmap** — timed learning milestones and recommended portfolio projects

---

## 🔒 Security Features

| Feature | Description |
|---------|-------------|
| **File Validation** | Enforces PDF-only uploads with a 5 MB size limit |
| **Input Sanitization** | Escapes HTML/XSS in all user-supplied text inputs |
| **Prompt Injection Detection** | Regex-based scanning for common injection patterns (e.g., *"ignore previous instructions"*) |

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| **Streamlit** | Web UI framework |
| **Google Gemini API** | LLM backbone (Gemini 2.5 Flash) |
| **Pydantic** | Structured output schemas for Gemini |
| **PyPDF** | PDF text extraction |
| **python-dotenv** | Environment variable management |

---

## 📄 License

This project was developed as a capstone for the **Gen AI 5-Day Intensive Vibe Coding Course**. See `LICENSE` for details if applicable.

---

## 👤 Author & Connect

Developed with 💻 by **Ibtihaj Ahmed Khan**
*Aspiring AI Developer & Machine Learning Enthusiast*

Let's collaborate and build the future of AI together!

[![GitHub](https://img.shields.io/badge/GitHub-ibtihajkhandev-181717?style=for-the-badge&logo=github)](https://github.com/ibtihajkhandev)
[![Kaggle](https://img.shields.io/badge/Kaggle-ibtihajahmedkhan-20BEFF?style=for-the-badge&logo=kaggle)](https://www.kaggle.com/ibtihajahmedkhan)
[![Hugging Face](https://img.shields.io/badge/🤗%20Hugging%20Face-Ibtihajkhan20-FFD21E?style=for-the-badge)](https://huggingface.co/Ibtihajkhan20)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Ibtihaj%20Ahmed%20Khan-0A66C2?style=for-the-badge&logo=linkedin)](https://www.linkedin.com/in/ibtihaj-ahmed-khan)
[![Email](https://img.shields.io/badge/Email-ibtihaj.khan.dev@gmail.com-D14836?style=for-the-badge&logo=gmail)](mailto:ibtihaj.khan.dev@gmail.com)
