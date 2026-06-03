# 🚀 AI Job Application Assistant

An intelligent, multi-agent AI system that automates the job application process — from ATS skill analysis to generating and sending tailored recruiter outreach emails — all powered by **LangGraph**, **Groq (LLaMA 3.3 70B)**, and **Streamlit**.

---

## 🎯 Project Overview

This project demonstrates a **production-style agentic AI pipeline** where multiple specialized agents collaborate in a structured graph to:

- Parse and extract skills from a resume (PDF)
- Extract required skills from a job description
- Perform semantic skill matching using sentence embeddings
- Calculate an ATS compatibility score
- Generate a professional, tailored recruiter outreach email
- Review and refine the email for grammar and professionalism
- Send the email via SMTP or open it directly in the user's email client

---

## 🧠 Multi-Agent Architecture

```
Resume Agent → JD Agent → Match Agent → Score Agent → Email Writer Agent → Reviewer Agent
```

Each agent is a focused node in a **LangGraph StateGraph**, passing shared state through the pipeline.

| Agent | Responsibility |
|---|---|
| `resume_agent` | Extracts skills from the uploaded PDF resume via LLM |
| `jd_agent` | Extracts required skills from the job description via LLM |
| `match_agent` | Semantically compares resume vs. JD skills using cosine similarity |
| `score_agent` | Calculates ATS match percentage |
| `email_writer_agent` | Generates a tailored professional outreach email |
| `reviewer_agent` | Refines email grammar, flow, and tone; returns structured XML output |

---

## ✨ Features

- 📄 **PDF Resume Parsing** — Extracts raw text using `pypdf`
- 🧠 **Semantic Skill Matching** — Uses `sentence-transformers` (`all-MiniLM-L6-v2`) + cosine similarity; not just keyword matching
- 📊 **ATS Score Gauge** — Visual percentage bar showing compatibility
- ✅ **Matched & Missing Skills** — Color-coded badge display
- ✉️ **AI-Written Outreach Email** — LLaMA 3.3 70B generates and reviews the email
- 📬 **SMTP Send or Mailto Link** — Send directly via Brevo SMTP or open in your email client
- 💡 **AI Refinement Insights** — Bullet-point changelog of improvements made by the reviewer agent
- 🎨 **Glassmorphic Dark UI** — Premium Streamlit interface with custom CSS

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Frontend | Streamlit |
| LLM | Groq API — LLaMA 3.3 70B Versatile |
| Agent Orchestration | LangGraph (StateGraph) |
| Semantic Similarity | Sentence-Transformers (`all-MiniLM-L6-v2`), Scikit-learn |
| PDF Parsing | pypdf |
| Email Sending | SMTP via Brevo, Python `smtplib` |
| Environment Config | python-dotenv |

---

## 📁 Project Structure

```
AI-Job-Application-Assistant/
│
├── app.py                        # Main Streamlit UI
├── requirements.txt
├── .env                          # API keys & SMTP credentials (not committed)
│
├── agents/
│   ├── state.py                  # Shared TypedDict AgentState
│   ├── supervisor.py             # LangGraph pipeline (graph builder)
│   ├── resume_agent.py           # Skill extractor from resume
│   ├── jd_agent.py               # Skill extractor from job description
│   ├── match_agent.py            # Semantic skill matcher
│   ├── score_agent.py            # ATS score calculator
│   ├── email_writer_agent.py     # Email generation agent
│   └── reviewer_agent.py         # Email reviewer & refinement agent
│
└── tools/
    ├── llm.py                    # Groq API wrapper
    ├── pdf_parser.py             # PDF text extractor
    ├── similarity.py             # Sentence embedding + cosine similarity
    └── email_tool.py             # SMTP email sender
```

---

## ⚙️ How to Run

### 1. Clone the Repository

```bash
git clone https://github.com/amritgupta0680/AI-Job-Application-Assistant.git
cd AI-Job-Application-Assistant
```

### 2. Create and Activate a Virtual Environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac / Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the root directory:

```env
GROQ_API_KEY=your_groq_api_key_here
EMAIL_ADDRESS=your_smtp_username
EMAIL_PASSWORD=your_smtp_password
SENDER_EMAIL=your_sender_email@gmail.com
```

Get your free Groq API key at [console.groq.com](https://console.groq.com)

### 5. Run the App

```bash
streamlit run app.py
```

---

## 🖥️ Application Flow

```
Upload Resume (PDF)
       ↓
  Extract Resume Text
       ↓
  LLM → Extract Resume Skills
       ↓
  LLM → Extract JD Skills
       ↓
  Semantic Similarity Matching (sentence-transformers)
       ↓
  ATS Score Calculation
       ↓
  LLM → Generate Tailored Email
       ↓
  LLM → Review & Refine Email
       ↓
  Display Score + Skills + Email → Send / Open in Mail
```

---

## 📦 Requirements

```
streamlit
langgraph
langchain
langchain-community
langchain-core
groq
pypdf
sentence-transformers
scikit-learn
python-dotenv
```

---

## 🔑 Environment Variables Reference

| Variable | Description |
|---|---|
| `GROQ_API_KEY` | API key from Groq Cloud |
| `EMAIL_ADDRESS` | SMTP login username (Brevo) |
| `EMAIL_PASSWORD` | SMTP API key or password |
| `SENDER_EMAIL` | The "From" email shown to the recruiter |

---

## 📌 Disclaimer

This project is built for **educational and portfolio purposes**. The AI-generated emails are a starting point — always review before sending to real recruiters.

---

## 👤 Author

**Amrit Gupta**
B.E. in Artificial Intelligence & Data Science

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue?style=flat&logo=linkedin)](https://www.linkedin.com/in/amrit-gupta-1162b232a/)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-black?style=flat&logo=github)](https://github.com/amritgupta0680)

---

## ⭐ Future Improvements

- Resume rewriting suggestions based on missing skills
- Support for multiple job descriptions at once
- Cover letter generation mode
- Deployment on Streamlit Cloud / Hugging Face Spaces
- LinkedIn outreach message generation

---

⭐ If you find this project useful, feel free to star the repository!
