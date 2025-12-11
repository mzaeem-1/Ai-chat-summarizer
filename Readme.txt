Quick Start: AI Chat Summarizer
1. Requirements
OS: Windows, Mac, or Linux.

Software: Python 3.8+.

Internet: Required for the first run only (to download the AI model).

2. One-Time Setup
Open your terminal in the project folder and run these 3 commands in order:

Create Environment:

Bash

python -m venv venv
Activate Environment:

Windows: venv\Scripts\activate

Mac/Linux: source venv/bin/activate

Install Libraries:

Bash

pip install -r requirements.txt
3. How to Run (Daily)
Open terminal and ensure environment is active (venv shows on the left).

Start the server:

Bash

uvicorn app:app --reload
Wait for the message: Application startup complete.

4. How to Use
Open your browser to: http://127.0.0.1:8000/static/index.html

Paste your chat text and click Summarize.

Troubleshooting
PowerShell Error? Run this command first: Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass

Stuck Loading? The first run downloads a 1GB file. Please be patient.