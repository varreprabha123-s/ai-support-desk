# SheCodes AI Support Desk

A simple Flask-based customer support desk that analyzes user messages and returns a ticket summary, priority, and suggested reply.

## Run locally

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Start the app:
   ```bash
   python app.py
   ```
3. Open:
   ```text
   http://127.0.0.1:5000
   ```

## Files
- app.py – Flask routes and ticket classification logic
- templates/index.html – home page form
- templates/result.html – ticket result page
- static/style.css – styling
