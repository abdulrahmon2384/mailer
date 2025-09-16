import random
import os, base64
from dotenv import load_dotenv
from email.mime.text import MIMEText
from datetime import datetime, timedelta
from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build



load_dotenv()


class _Easymail:
    def __init__(self):
        self.creds = None
        self.service = None
        self._subject = ""
        self._recipient = ""

    def credentials(self, client_secret_file=None, token_file="token.json", secret=None, token=None):
        """Authenticate Gmail API using client secret and save token."""
        scopes = ["https://www.googleapis.com/auth/gmail.send"]

        if token:
            self.creds = Credentials.from_authorized_user_info(token, scopes)
        elif os.path.exists(token_file):
            self.creds = Credentials.from_authorized_user_file(token_file, scopes)

        if not self.creds or not self.creds.valid:
            if self.creds and self.creds.expired and self.creds.refresh_token:
                self.creds.refresh(Request())
            elif secret:
                flow = InstalledAppFlow.from_client_secrets_info(secret, scopes)
                self.creds = flow.run_local_server(port=0, open_browser=False)
            elif client_secret_file:
                flow = InstalledAppFlow.from_client_secrets_file(client_secret_file, scopes)
                self.creds = flow.run_local_server(port=0, open_browser=False)

            # Save token for future use
            with open(token_file, "w") as f:
                f.write(self.creds.to_json())

        self.service = build("gmail", "v1", credentials=self.creds)

    class _SendMail:
        def __init__(self, parent):
            self.parent = parent

        def subject(self, text):
            self.parent._subject = text

        def recipient(self, email):
            self.parent._recipient = email

        def __call__(self):
            """Send OTP email with HTML template."""
            if not self.parent._subject or not self.parent._recipient:
                raise ValueError("Subject and recipient must be set before sending.")

            # Generate OTP
            otp = str(random.randint(100000, 999999))
            time_sent = datetime.utcnow()
            expiration_time = (time_sent + timedelta(minutes=5)).strftime("%H:%M:%S UTC")

            # Build HTML body
            body = f"""
            <!DOCTYPE html>
            <html lang="en">
            <head>
                <meta charset="UTF-8">
                <meta name="viewport" content="width=device-width, initial-scale=1.0">
                <title>{self.parent._subject}</title>
                <style>
                    body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; }}
                    .container {{ width: 100%; max-width: 600px; margin: 0 auto; background-color: #ffffff; border-radius: 8px; overflow: hidden; }}
                    .header {{ background-color: #008080; padding: 20px; text-align: center; }}
                    .header h1 {{ color: #ffffff; margin: 0; font-size: 24px; }}
                    .content {{ padding: 30px; color: #333333; }}
                    .content p {{ font-size: 16px; line-height: 1.5; color: #555555; }}
                    .otp-code {{ font-size: 36px; font-weight: bold; color: #004d4d; text-align: center; margin: 20px 0; }}
                    .footer {{ background-color: #f2f4f6; padding: 20px; text-align: center; font-size: 12px; color: #777777; }}
                </style>
            </head>
            <body>
                <div class="container">
                    <div class="header">
                        <h1>Intelleva Security</h1>
                    </div>
                    <div class="content">
                        <p>Hello,</p>
                        <p>Your One-Time Password (OTP) for verification is:</p>
                        <div class="otp-code">{otp}</div>
                        <p>This code is valid for 5 minutes and will expire at <strong>{expiration_time}</strong>.</p>
                        <p>If you did not request this code, please disregard this email or contact support.</p>
                        <p>Thank you,<br>The Intelleva Team</p>
                    </div>
                    <div class="footer">
                        <p>&copy; {time_sent.year} Intelleva. All rights reserved.</p>
                        <p>This is an automated message. Please do not reply to this email.</p>
                    </div>
                </div>
            </body>
            </html>
            """

            # Create MIME message
            message = MIMEText(body, "html")
            message["to"] = self.parent._recipient
            message["subject"] = self.parent._subject
            raw_message = base64.urlsafe_b64encode(message.as_bytes()).decode()
            send_message = {"raw": raw_message}

            # Send email
            self.parent.service.users().messages().send(userId="me", body=send_message).execute()

            # Return JSON response
            return {
                "message": f"An OTP has been sent to {self.parent._recipient}.",
                "otp": otp,
                "time_sent": time_sent.isoformat() + "Z"
            }


def send_email_gmail_api(receiver_email: str, subject: str, secret=None, token=None):
    """
    Send an email using the Gmail API.
    :param receiver_email: The recipient's email address.
    :param subject: Subject of the email.
    :param secret: The client secret data.
    :param token: The token data.
    """
    try:
        mail = _Easymail()
        mail.credentials(client_secret_file="client_secret.json", secret=secret, token=token)
        send_mail = mail._SendMail(mail)
        send_mail.subject(subject)
        send_mail.recipient(receiver_email)
        result = send_mail()
        return {**result, "success": True}
    except Exception as e:
        return {"success": False, "error": str(e)}
