# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests: `pip install pytest && pytest -q`. Three tests fail today. See `ISSUE.md`.

## Run the API
`pip install -r requirements.txt && flask --app app run` then open `/jobs?city=Pune&q=analyst`.
Deploy: Build `pip install -r requirements.txt`, Start `gunicorn app:app`.
