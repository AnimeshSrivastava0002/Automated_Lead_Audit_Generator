from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key="Your_GROQ_API_Key_Here",
    base_url="https://api.groq.com/openai/v1"
)

def generate_ai_report(company, industry, scraped_data):

    prompt = f"""
    You are an elite AI business consultant.

    Generate a highly professional and personalized
    business audit report.

    COMPANY NAME:
    {company}

    INDUSTRY:
    {industry}

    WEBSITE TITLE:
    {scraped_data['title']}

    WEBSITE DESCRIPTION:
    {scraped_data['description']}

    WEBSITE HEADINGS:
    {scraped_data['headings']}

    Create these sections:

    1. Executive Summary
    2. Brand Positioning Analysis
    3. Growth Opportunities
    4. Customer Experience Suggestions
    5. AI Automation Opportunities
    6. Website & Messaging Improvements
    7. Final Recommendations

    Make it:
    - highly personalized
    - professional
    - concise but insightful
    - modern consulting style
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.7
    )

    return response.choices[0].message.content