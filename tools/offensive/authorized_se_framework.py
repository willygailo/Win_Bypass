# =============================================
# SOCIAL ENGINEERING FRAMEWORK
# Phishing simulation & SE campaign tool
# Para sa authorized engagements lamang
# =============================================

import os
import sys
import json
import datetime

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

from core.pentest_logger import PentestLogger


class SocialEngineeringFramework:
    def __init__(self, authorized_domain):
        self.authorized = authorized_domain
        self.campaigns = []

    def generate_phishing_templates(self):
        domain = self.authorized
        templates = [
            {
                "name": "Password Expiry",
                "subject": f"URGENT: Your {domain} password expires today",
                "body": (
                    f"Dear Employee,\n\n"
                    f"Your {domain} password will expire in 2 hours. "
                    f"Click the link below to reset it immediately:\n\n"
                    f"http://lab-controlled-site.local/reset?user=target\n\n"
                    f"If you do not reset your password, you will lose access "
                    f"to all company systems.\n\n"
                    f"IT Support Team"
                ),
                "category": "credential_harvest",
            },
            {
                "name": "IT Help Desk",
                "subject": "Action Required: System Maintenance Tonight",
                "body": (
                    "Hello,\n\n"
                    "The IT department will be performing maintenance on all "
                    "workstations tonight. Please download and run the attached "
                    "update tool before 5 PM to avoid service interruption.\n\n"
                    "File: IT_Update_Tool.exe\n\n"
                    "IT Help Desk"
                ),
                "category": "payload_delivery",
            },
            {
                "name": "Invoice Attached",
                "subject": f"Invoice #{datetime.datetime.now().strftime('%Y%m%d')}-001 from {domain}",
                "body": (
                    f"Please find attached the invoice for services rendered. "
                    f"Kindly review and process payment at your earliest convenience.\n\n"
                    f"View Invoice: http://lab-controlled-site.local/invoice\n\n"
                    f"Accounts Department"
                ),
                "category": "link_harvest",
            },
            {
                "name": "New HR Policy",
                "subject": "Updated Remote Work Policy - Acknowledgement Required",
                "body": (
                    "All staff,\n\n"
                    "Please review and acknowledge the updated remote work policy "
                    "by end of week. Click below to access the document:\n\n"
                    "http://lab-controlled-site.local/policy\n\n"
                    "Failure to acknowledge may result in suspension of remote "
                    "work privileges.\n\n"
                    "Human Resources"
                ),
                "category": "engagement",
            },
            {
                "name": "Suspicious Login Alert",
                "subject": "SECURITY ALERT: Unusual sign-in detected",
                "body": (
                    "We detected a sign-in to your account from an unrecognized "
                    "device in Jakarta, Indonesia.\n\n"
                    "If this was you, you can ignore this message.\n"
                    "If this wasn't you, secure your account immediately:\n\n"
                    "http://lab-controlled-site.local/secure\n\n"
                    "Account Security Team"
                ),
                "category": "credential_harvest",
            },
        ]
        return templates

    def generate_landing_page(self, template_name="default"):
        html = f"""<!DOCTYPE html>
<html>
<head>
    <title>{self.authorized} - Login</title>
    <style>
        body {{ font-family: Arial; background: #f0f2f5; display: flex;
               justify-content: center; align-items: center; height: 100vh; margin: 0; }}
        .login-box {{ background: white; padding: 40px; border-radius: 8px;
                      box-shadow: 0 2px 10px rgba(0,0,0,0.1); width: 350px; }}
        h2 {{ text-align: center; color: #333; }}
        input {{ width: 100%; padding: 12px; margin: 8px 0; box-sizing: border-box;
                 border: 1px solid #ddd; border-radius: 4px; }}
        button {{ width: 100%; padding: 12px; background: #1a73e8; color: white;
                  border: none; border-radius: 4px; cursor: pointer; font-size: 16px; }}
        button:hover {{ background: #1557b0; }}
        .footer {{ text-align: center; margin-top: 20px; font-size: 12px; color: #999; }}
    </style>
</head>
<body>
    <div class="login-box">
        <h2>{self.authorized}</h2>
        <form action="/collect" method="POST">
            <input type="email" name="email" placeholder="Email" required>
            <input type="password" name="password" placeholder="Password" required>
            <button type="submit">Sign In</button>
        </form>
        <div class="footer">Authorized Security Assessment - Lab Environment</div>
    </div>
</body>
</html>"""
        return html

    def generate_report(self):
        templates = self.generate_phishing_templates()
        report = {
            "domain": self.authorized,
            "generated": datetime.datetime.now().isoformat(),
            "templates": templates,
            "landing_page": "lab_landing_page.html",
        }
        return report

    def export_campaign(self, output_dir=None):
        if output_dir is None:
            output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "se_output")
        os.makedirs(output_dir, exist_ok=True)

        # Export templates
        report = self.generate_report()
        with open(os.path.join(output_dir, "templates.json"), "w") as f:
            json.dump(report, f, indent=2)

        # Export landing page
        html = self.generate_landing_page()
        with open(os.path.join(output_dir, "lab_landing_page.html"), "w") as f:
            f.write(html)

        # Export each template as separate email file
        for i, tmpl in enumerate(report["templates"]):
            email_file = os.path.join(output_dir, f"email_{i+1}_{tmpl['category']}.txt")
            with open(email_file, "w") as f:
                f.write(f"Subject: {tmpl['subject']}\n\n{tmpl['body']}")

        return output_dir


def interactive_mode():
    logger = PentestLogger("se_framework")

    print("""
    ╔══════════════════════════════════════════╗
    ║     SOCIAL ENGINEERING FRAMEWORK         ║
    ║     Authorized Engagements Only           ║
    ╚══════════════════════════════════════════╝
    """)

    domain = input("  Authorized domain (e.g., targetcorp.com): ").strip()
    if not domain:
        logger.error("Domain required")
        return

    framework = SocialEngineeringFramework(domain)

    print("\n  [1] View phishing templates")
    print("  [2] Generate landing page")
    print("  [3] Export full campaign")
    print("  [0] Back")

    choice = input("\n  Select: ").strip()

    if choice == "1":
        templates = framework.generate_phishing_templates()
        for i, t in enumerate(templates, 1):
            print(f"\n  --- Template {i}: {t['name']} ---")
            print(f"  Category: {t['category']}")
            print(f"  Subject: {t['subject']}")
            print(f"  Body:\n{t['body']}")

    elif choice == "2":
        html = framework.generate_landing_page()
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lab_landing_page.html")
        with open(out_path, "w") as f:
            f.write(html)
        logger.success(f"Landing page saved: {out_path}")

    elif choice == "3":
        out_dir = framework.export_campaign()
        logger.success(f"Campaign exported to: {out_dir}")
        logger.info("Contents: templates.json, lab_landing_page.html, email_*.txt")

    logger.save_report()


if __name__ == "__main__":
    interactive_mode()
