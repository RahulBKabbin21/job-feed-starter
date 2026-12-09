import os
from flask import Flask, jsonify, render_template, request
from jobfeed.feed import load, search

app = Flask(__name__)
JOBS = load()


def _parse_bool(value, default=True):
    if value is None or value == "":
        return default
    v = value.strip().lower()
    if v in ("true", "1", "yes"):
        return True
    if v in ("false", "0", "no"):
        return False
    return None


@app.get("/")
def index():
    cities = sorted({j["city"] for j in search(JOBS, fresher_only=True)})
    return render_template("index.html", cities=cities)


@app.get("/jobs")
def get_jobs():
    city = request.args.get("city")
    q = request.args.get("q")
    fresher_only = _parse_bool(request.args.get("fresher_only"), default=True)

    if fresher_only is None:
        return jsonify({"error": "Invalid 'fresher_only' parameter. Use true or false."}), 400

    results = search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)
    return jsonify(results), 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
