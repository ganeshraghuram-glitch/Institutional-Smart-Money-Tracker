# CCaaS Leadership Job Scout

Pulls leadership/management openings across CCaaS vendors and partner/SI companies
(LinkedIn, Indeed, Naukri, Glassdoor, company career pages) and delivers them to WhatsApp.

## Setup
```bash
pip install -r requirements.txt
```

## Environment
```bash
export ANTHROPIC_API_KEY="sk-ant-..."
export TWILIO_ACCOUNT_SID="AC..."
export TWILIO_AUTH_TOKEN="..."
export TWILIO_WHATSAPP_FROM="whatsapp:+14155238886"   # your Twilio WhatsApp sender
export WHATSAPP_TO="whatsapp:+9198XXXXXXXX"           # your number
export JOB_REGION="India, APAC, remote-global"        # optional
```

## Run
```bash
python3 ccaas_job_agent.py
```

## As a Claude Code subagent
The agent at `.claude/agents/ccaas-job-scout.md` lets you invoke it conversationally:
> "Run the ccaas-job-scout"

## Schedule (daily 8 AM IST)
```bash
crontab -e
30 2 * * * cd /path/to/ccaas-job-agent && /usr/bin/python3 ccaas_job_agent.py >> run.log 2>&1
```
(02:30 UTC = 08:00 IST)

## Customize
- `TARGET_COMPANIES` — add/remove employers
- `LEADERSHIP_TERMS` — adjust seniority floor
- Role count — change "12 most relevant" in the prompt

## Note on LinkedIn
LinkedIn blocks scraping; this agent reads LinkedIn Jobs results via web search rather
than the LinkedIn API. For guaranteed direct-feed coverage, add the LinkedIn Talent
Solutions API or a job-board aggregator API as a future enhancement.
