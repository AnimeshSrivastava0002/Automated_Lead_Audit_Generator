from flask import Flask, render_template, request
from services.scraper import scrape_website
from services.ai_report import generate_ai_report
from services.pdf_generator import create_pdf
from services.email_service import send_email

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():

    name = request.form.get('name')
    email = request.form.get('email')
    company = request.form.get('company')
    website = request.form.get('website')
    industry = request.form.get('industry')

    scraped_data = scrape_website(website)

    print("\n SCRAPED DATA:")
    report = generate_ai_report(
    company,
    industry,
    scraped_data
)
    
    pdf_path = create_pdf(company, report)
    send_email(
    email,
    pdf_path,
    company
)

    print("\nEMAIL SENT SUCCESSFULLY")

    print("\nPDF GENERATED:")
    print(pdf_path)

    print("\nAI REPORT:\n")
    print(report)

    
    return f"""
    <h1>AI Audit Generated Successfully</h1>
    <p>PDF saved at:</p>
    <p>{pdf_path}</p>
    """

if __name__ == '__main__':
    app.run(debug=True)