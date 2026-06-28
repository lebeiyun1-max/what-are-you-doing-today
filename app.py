import os
from datetime import datetime

from flask import Flask, jsonify, request, session

ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "1234")
SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key")

app = Flask(__name__, static_folder=".", static_url_path="")
app.secret_key = SECRET_KEY

notes = []


def note_to_dict(note):
    return {
        "id": note["id"],
        "text": note["text"],
        "createdAt": note["createdAt"].isoformat(),
        "replies": note["replies"],
    }


@app.route("/")
def index():
    return app.send_static_file("index.html")


@app.route("/api/status")
def status():
    return jsonify({"isOwner": session.get("is_owner", False)})


@app.route("/api/login", methods=["POST"])
def login():
    data = request.get_json(force=True)
    if not data or "password" not in data:
        return jsonify({"error": "missing password"}), 400

    if data["password"] == ADMIN_PASSWORD:
        session["is_owner"] = True
        return jsonify({"success": True})

    return jsonify({"success": False, "error": "invalid password"}), 401


@app.route("/api/logout", methods=["POST"])
def logout():
    session.pop("is_owner", None)
    return jsonify({"success": True})


@app.route("/api/notes", methods=["GET", "POST"])
def notes_route():
    if request.method == "GET":
        return jsonify([note_to_dict(note) for note in notes])

    data = request.get_json(force=True)
    text = (data.get("text") or "").strip()
    if not text:
        return jsonify({"error": "message is required"}), 400

    note = {
        "id": int(datetime.utcnow().timestamp() * 1000),
        "text": text,
        "createdAt": datetime.utcnow(),
        "replies": [],
    }
    notes.insert(0, note)
    return jsonify(note_to_dict(note)), 201


@app.route("/api/reply", methods=["POST"])
def add_reply():
    if not session.get("is_owner"):
        return jsonify({"error": "owner required"}), 401

    data = request.get_json(force=True)
    note_id = data.get("noteId")
    reply_text = (data.get("replyText") or "").strip()

    if not note_id or not reply_text:
        return jsonify({"error": "noteId and replyText are required"}), 400

    note = next((item for item in notes if item["id"] == note_id), None)
    if not note:
        return jsonify({"error": "note not found"}), 404

    note["replies"].append(reply_text)
    return jsonify({"success": True})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
