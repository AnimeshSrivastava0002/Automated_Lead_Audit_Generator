import smtplib
from email.message import EmailMessage

EMAIL_ADDRESS = "Your_Email_Here"
EMAIL_PASSWORD = "Your_Email_Password_Here"

def send_email(to_email, pdf_path, company):

    try:

        print("STARTING EMAIL PROCESS")

        msg = EmailMessage()

        msg['Subject'] = f"{company} - AI Business Audit"
        msg['From'] = EMAIL_ADDRESS
        msg['To'] = to_email

        msg.set_content(
            f"""
            Hello,

            Attached is your personalized AI-generated
            business audit report for {company}.

            Regards,
            SimplifIQ AI
            """
        )

        print("ATTACHING PDF")

        with open(pdf_path, 'rb') as f:

            file_data = f.read()

            msg.add_attachment(
                file_data,
                maintype='application',
                subtype='pdf',
                filename='AI_Audit_Report.pdf'
            )

        print("CONNECTING TO SMTP")

        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:

            smtp.login(
                EMAIL_ADDRESS,
                EMAIL_PASSWORD
            )

            print("LOGIN SUCCESS")

            smtp.send_message(msg)

            print("EMAIL SENT SUCCESSFULLY")

    except Exception as e:

        print("EMAIL ERROR:")
        print(e)