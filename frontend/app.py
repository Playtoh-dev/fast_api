import os
from typing import Any

import requests
from flask import Flask, redirect, render_template, request, url_for


app = Flask(__name__)
API_BASE_URL = os.getenv("API_BASE_URL", "http://backend:8000")


def parse_response(resp: requests.Response) -> dict[str, Any]:
    try:
        body = resp.json()
    except ValueError:
        body = {"status": False, "message": resp.text, "data": None, "status_code": resp.status_code}

    if isinstance(body, dict) and "status_code" not in body:
        body["status_code"] = resp.status_code
    return body


def safe_request(method: str, path: str, **kwargs: Any) -> dict[str, Any]:
    try:
        resp = requests.request(method, f"{API_BASE_URL}{path}", timeout=15, **kwargs)
        return parse_response(resp)
    except requests.RequestException as exc:
        return {"status": False, "message": f"API call failed: {exc}", "data": None, "status_code": 500}


@app.get("/")
def index():
    issues_resp = safe_request("GET", "/api/v1/issues/")
    return render_template("index.html", issues=issues_resp.get("data") or [], issues_resp=issues_resp)


@app.post("/issues/create")
def create_issue():
    payload = {
        "title": request.form.get("title", ""),
        "description": request.form.get("description", ""),
        "status": request.form.get("status", "open"),
        "priority": request.form.get("priority", "medium"),
    }
    resp = safe_request("POST", "/api/v1/issues/", json=payload)
    return redirect(url_for("index", msg=resp.get("message", "Done")))


@app.post("/issues/get")
def get_issue():
    issue_id = request.form.get("issue_id", "").strip()
    resp = safe_request("GET", f"/api/v1/issues/{issue_id}")
    return render_template("index.html", issues=[], selected_issue=resp, issues_resp={"message": "Single issue lookup"})


@app.post("/issues/delete")
def delete_issue():
    issue_id = request.form.get("delete_issue_id", "").strip()
    resp = safe_request("DELETE", f"/api/v1/issues/{issue_id}")
    return redirect(url_for("index", msg=f"Delete response: {resp.get('message', 'Done')}"))


@app.post("/auth/register")
def register():
    consumer_id = request.form.get("consumerid", "").strip()
    consumer_key = request.form.get("consumerkey", "").strip()
    resp = safe_request(
        "POST",
        "/api/v1/auth/register",
        params={"consumerid": consumer_id, "consumerkey": consumer_key},
    )
    return render_template("index.html", issues=[], auth_register_resp=resp, issues_resp={"message": "Auth register"})


@app.post("/auth/token")
def token():
    bearer_token = request.form.get("bearer_token", "").strip()
    consumer_id = request.form.get("consumer_id_header", "").strip()
    scopes = request.form.get("scopes", "").strip()
    headers = {"Authorization": f"Bearer {bearer_token}", "consumerId": consumer_id}
    if scopes:
        headers["scopes"] = scopes
    resp = safe_request("POST", "/api/v1/auth/token", headers=headers)
    return render_template("index.html", issues=[], auth_token_resp=resp, issues_resp={"message": "Auth token"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
