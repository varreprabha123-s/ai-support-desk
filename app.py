from flask import Flask, render_template, request
import json
import random
from pathlib import Path

app = Flask(__name__)


def load_faq():
    faq_path = Path(app.root_path) / "static" / "data" / "faq.json"
    if faq_path.exists():
        with faq_path.open("r", encoding="utf-8") as handle:
            return json.load(handle)
    return []


@app.route("/")
def home():
    return render_template("index.html", faq_items=load_faq())


@app.route("/submit", methods=["POST"])
def submit():
    message = (request.form.get("message") or "").strip().lower()

    issue_type = "General"
    priority = "Low"
    reply = "Thank you for contacting support. Our team will get back to you soon."

    if "login" in message or "password" in message:
        issue_type = "Account Issue"
        priority = "Medium"
        reply = "Please try resetting your password from the account settings."
    elif "payment" in message or "refund" in message:
        issue_type = "Billing Issue"
        priority = "High"
        reply = "We are checking your payment issue. Our billing team will contact you."
    elif "bug" in message or "error" in message:
        issue_type = "Technical Issue"
        priority = "High"
        reply = "Please restart the application. If the issue continues, we will investigate."
    elif "hack" in message or "security" in message:
        issue_type = "Security Alert"
        priority = "Urgent"
        reply = "This issue has been escalated to our security team immediately."

    ticket_id = f"TKT-{random.randint(1000, 9999)}"
    escalation = "YES" if priority in ["High", "Urgent"] else "NO"

    return render_template(
        "result.html",
        ticket_id=ticket_id,
        issue_type=issue_type,
        priority=priority,
        escalation=escalation,
        reply=reply,
    )


if __name__ == "__main__":
    app.run(debug=True)
