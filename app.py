from flask import Flask, jsonify, request, send_from_directory
from jobfeed.feed import load, search

app = Flask(__name__)
JOBS = load()


@app.get("/")
def home():
    return send_from_directory("public", "index.html")

@app.get("/jobs")
def jobs():
    fresher = request.args.get("fresher_only", "true").lower() != "false"
    res = search(JOBS, city=request.args.get("city"), role_contains=request.args.get("q"), fresher_only=fresher)
    return jsonify(count=len(res), jobs=res)