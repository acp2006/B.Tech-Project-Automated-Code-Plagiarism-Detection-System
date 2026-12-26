import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import Optional
from app.core.config import settings

class EmailService:
    """
    Abstract Email Provider Service.
    Supports SMTP dispatch when configured or logs to memory/stdout for local development.
    """

    def __init__(self):
        self.smtp_host = settings.SMTP_HOST
        self.smtp_port = settings.SMTP_PORT
        self.smtp_username = settings.SMTP_USERNAME
        self.smtp_password = settings.SMTP_PASSWORD
        self.smtp_from = settings.SMTP_FROM

    def send_activation_otp_email(self, to_email: str, otp: str, expire_minutes: int = 5) -> bool:
        """
        Sends account activation email containing the cryptographically generated 6-digit OTP.
        """
        subject = "Account Verification"
        body_text = f"""AUTOMATED CODE PLAGIARISM & STRUCTURAL DEFECT DETECTOR
Official Academic Evaluation Portal

Your account activation verification code is:

{otp}

This code expires in {expire_minutes} minutes.

If you did not request this verification, contact your university administrator immediately.

Note: Never share this OTP or your credentials with anyone.
"""

        # If SMTP is configured, attempt real email delivery
        if self.smtp_host and self.smtp_username and self.smtp_password:
            try:
                msg = MIMEMultipart()
                msg['From'] = self.smtp_from
                msg['To'] = to_email
                msg['Subject'] = subject
                msg.attach(MIMEText(body_text, 'plain'))

                server = smtplib.SMTP(self.smtp_host, self.smtp_port)
                server.starttls()
                server.login(self.smtp_username, self.smtp_password)
                server.send_message(msg)
                server.quit()
                return True
            except Exception as e:
                print(f"[EmailService Error] Failed to send SMTP email to {to_email}: {e}")
                return False
        else:
            # Local Development / Testing Fallback
            print(f"[EmailService Mock] Dispatching Activation OTP Email to {to_email}: OTP={otp}")
            return True
