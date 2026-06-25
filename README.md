✈️ SkillPilot — AI Career Navigator

A multi-agent AI system that analyzes your resume, identifies skill gaps against a target career role, and generates a personalized career transition roadmap — all powered by Google Gemini.
Built with Streamlit, Google Gemini API, and Pydantic for structured AI outputs.
🎯 What It Does

Upload your PDF resume and specify your target career goal. SkillPilot orchestrates four specialized AI agents in sequence to produce a comprehensive career transition report:
Resume Parsing → Extracts structured profile data from your PDF
Skill Gap Analysis → Compares your skills against the target role requirements
Roadmap Generation → Creates a step-by-step learning path with portfolio projects
Executive Synthesis → Produces an actionable summary with immediate next steps
🏗️ Architecture

┌─────────────────────────────────────────────────────┐
│                   Streamlit UI (app.py)              │
│         User Input → Orchestration → Report Display  │
└──────────┬────────────────────────────────┬──────────┘
           │                                │
    ┌──────▼──────┐                  ┌──────▼──────┐
    │  Security   │                  │  UI Styles  │
    │ Guardrails  │                  │  (Premium)  │
    └──────┬──────┘                  └─────────────┘
           │
    ┌──────▼──────────────────────────────────────────┐
    │              Agent Pipeline (Sequential)         │
    │                                                  │
    │  ┌──────────────┐    ┌───────────────────────┐   │
    │  │ Resume Agent  │───▶│  Skill Analysis Agent │   │
    │  │  (PDF → JSON) │    │  (Gap Identification) │   │
    │  └──────────────┘    └───────────┬───────────┘   │
    │                                  │               │
    │  ┌──────────────────┐    ┌───────▼───────────┐   │
    │  │ Final Report Agent│◀──│Career Planning Agent│  │
    │  │  (Executive Brief)│    │ (Roadmap + Projects)│  │
    │  └──────────────────┘    └───────────────────┘   │
    └──────────────────────────────────────────────────┘

Agent Details

AgentFileRoleAI ModelResumeAgentagents/resume_agent.pyExtracts structured profile from PDF resumes via GeminiGemini 2.5 FlashSkillAnalysisAgentagents/skill_agent.pyPerforms skill gap analysis against the target roleGemini 2.5 FlashCareerPlanningAgentagents/career_agent.pyGenerates learning milestones and portfolio projectsGemini 2.5 FlashFinalReportAgentagents/report_agent.pySynthesizes an executive career transition reportGemini 2.5 Flash
📁 Project Structure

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

🚀 Getting Started

Prerequisites

Python 3.10+
A Google Gemini API key (Get one from Google AI Studio)
Installation

Clone the repository
git clone <repository-url>cd capstone_project

Create a virtual environment
python -m venv venv# Windows
venv\Scripts\activate# macOS / Linuxsource venv/bin/activate

Install dependencies
pip install -r requirements.txt

Configure environment variables
cp .env.example .env

Open .env and set your Google Gemini API key:
GOOGLE_API_KEY="your-api-key-here"

Running the App

streamlit run app.py

The app will open at http://localhost:8501.
🖥️ Usage

Enter your Target Career Goal (e.g., "Senior Machine Learning Engineer")
Set your Years of Experience
Upload your Resume as a PDF (max 5 MB)
Click 🚀 Analyze & Generate Roadmap
The system will sequentially run all four agents and display:
Candidate Profile — parsed name, email, summary, and experience
Executive Synthesis — high-level transition assessment with immediate action steps
Skill Gap Analysis — compatibility score, matching skills, and missing skills
Career Roadmap — timed learning milestones and recommended portfolio projects
🔒 Security Features

FeatureDescriptionFile ValidationEnforces PDF-only uploads with a 5 MB size limitInput SanitizationEscapes HTML/XSS in user-supplied text inputsPrompt Injection DetectionRegex-based scanning for common injection patterns (e.g., "ignore previous instructions")
🛠️ Tech Stack

TechnologyPurposeStreamlitWeb UI frameworkGoogle Gemini APILLM backbone (Gemini 2.5 Flash)PydanticStructured output schemas for GeminiPyPDFPDF text extractionpython-dotenvEnvironment variable management
📄 License

This project was developed as a capstone project for the Gen AI 5-Day Intensive Vibe Coding Course. See LICENSE for details if applicable.

---

## 👤 Author & Connect

Developed with 💻 by **Ibtihaj Ahmed Khan**
*Aspiring AI Developer & Machine Learning Enthusiast*


Let's collaborate and build the future of AI together! Connect with me on my professional profiles:

* **🐙 GitHub:** [@ibtihajkhandev](https://github.com/ibtihajkhandev)
* **📊 Kaggle:** [@ibtihajahmedkhan](https://www.kaggle.com/ibtihajahmedkhan)
* **🤗 Hugging Face:** [@Ibtihajkhan20](https://huggingface.co/Ibtihajkhan20)
* **💼 LinkedIn:** [Ibtihaj Ahmed Khan](https://www.linkedin.com/in/ibtihaj-ahmed-khan)
* **📧 Professional Email:** [ibtihaj.khan.dev@gmail.com](mailto:ibtihaj.khan.dev@gmail.com)

---
