Step 1: Clone the Project
Download the automation system from GitHub
git clone https://github.com/YOUR_USERNAME/ai-daily-newsletter.git
cd ai-daily-newsletter
Step 2: Setup Environment
Install dependencies & configure environment
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
Add your:
OpenAI API Key
AWS SES Email
News sources (RSS/APIs)
Step 3: Run AI Pipeline
Run the local preview before sending emails
set -a && source .env && set +a
PYTHONPATH=src python3 run_local.py
Step 4: Preview Newsletter
Open the generated file
open local_digest_preview.html
See your AI-generated newsletter instantly ✨
Step 5: Automate with AWS
Deploy using:
AWS Lambda (execution)
EventBridge (scheduler)
SES (email delivery)
Now your newsletter runs daily on autopilot
