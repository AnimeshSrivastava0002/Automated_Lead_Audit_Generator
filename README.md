# SimplifIQ - AI Lead Automation System

An AI-powered lead intake and business audit automation platform built using Flask, Groq LLMs, and automated PDF/email workflows.

---

# Overview

This project automates the entire lead follow-up workflow for businesses.

When a prospect submits their company details, the system automatically:

1. Captures lead information
2. Scrapes and enriches company website data
3. Generates a personalized AI business audit
4. Creates a professional PDF report
5. Emails the report to the prospect

The workflow runs fully automatically without human intervention.

---

# Features

- AI-powered business audit generation
- Real-time website scraping and enrichment
- Automated PDF report creation
- Automatic email delivery
- Personalized consulting-style insights
- Modern responsive UI
- Fault-tolerant scraping fallback handling

---

# Tech Stack

## Backend
- Python
- Flask

## AI
- Groq API
- Llama 3.3 70B Versatile

## Web Scraping
- BeautifulSoup
- Requests

## PDF Generation
- ReportLab

## Email Automation
- SMTP (Gmail)

## Frontend
- HTML
- TailwindCSS

---

# Workflow Architecture

Lead Form Submission
↓
Website Scraping & Enrichment
↓
AI Report Generation
↓
PDF Creation
↓
Automated Email Delivery

---

# Setup Instructions

## 1. Clone Repository

```bash
git clone <repo-url>
cd simplifiq-ai-automation
```

## 2. Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## 4. Run Application

```bash
python app.py
```

## 5. Open In Browser

```txt
http://127.0.0.1:5000
```

---

# Project Structure

```txt
simplifiq-ai-automation/
│
├── app.py
├── requirements.txt
│
├── templates/
│   └── index.html
│
├── services/
│   ├── scraper.py
│   ├── ai_report.py
│   ├── pdf_generator.py
│   └── email_service.py
│
└── generated_reports/
```

---

# Engineering Decisions

## Why Flask?
Flask was chosen because it is lightweight, fast to prototype with, and ideal for workflow-based AI automation systems.

## Why Groq?
Groq provides extremely fast inference speeds with OpenAI-compatible APIs, making it suitable for real-time personalized report generation.

## Why Website Scraping?
Website scraping allows contextual enrichment of submitted company data, enabling more personalized AI-generated audits.

---

# Error Handling

The system includes fallback handling for:
- failed scraping attempts
- missing metadata
- incomplete website data
- email delivery failures

---

# Limitations

- Some modern websites heavily depend on JavaScript rendering
- SMTP email sending depends on Gmail configuration
- AI output quality depends on website content quality

---

# Future Improvements

- Google Sheets lead logging
- Google Drive PDF archiving
- Async task queues
- Better PDF styling
- CRM integrations
- Multi-user dashboard
- Deployment to cloud infrastructure

---

# Demo Outcome

The final system successfully automates:
- lead intake
- company research
- AI analysis
- PDF generation
- automated outreach

creating a highly personalized first interaction for potential clients.