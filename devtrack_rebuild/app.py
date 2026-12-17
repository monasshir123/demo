import os
import sqlite3
from datetime import datetime, timedelta
from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from database import init_db, get_db_connection

app = Flask(__name__)
app.secret_key = os.environ.get("DEVTRACK_SECRET_KEY", "change-this-devtrack-secret")

# IMPORTANT:
# Set DEVTRACK_ADMIN_PASSWORD in your deployment environment.
ADMIN_PASSWORD = os.environ.get("DEVTRACK_ADMIN_PASSWORD", "Monas@21234")

LANGUAGE_TOPICS = {
    "C": ["Introduction", "Variables", "Data Types", "Operators", "Input Output",
          "If Else", "Switch Case", "Loops", "Functions", "Arrays", "Strings",
          "Pointers", "Structures", "File Handling"],
    "C++": ["Basics", "Variables", "Functions", "Arrays", "Pointers", "Classes",
            "Objects", "Inheritance", "Polymorphism", "STL"],
    "Python": ["Basics", "Variables", "Data Types", "Lists", "Tuples",
               "Dictionary", "Loops", "Functions", "OOP", "File Handling"],
    "Java": ["Basics", "Variables", "Data Types", "Classes", "Objects",
             "Inheritance", "Polymorphism", "Exception Handling"],
    "JavaScript": ["Variables", "Functions", "Arrays", "Objects", "DOM",
                   "Events", "Promises", "Async Await"],
    "DSA": ["Arrays", "Linked List", "Stack", "Queue", "Recursion", "Sorting",
            "Searching", "Hashing", "Trees", "Graphs", "Dynamic Programming"]
}

init_db()


def logged_in():
    return "user_id" in session


def require_api_login():
    if not logged_in():
        return jsonify({"success": False, "message": "Login required"}), 401
    return None


def active_streak(conn, user_id):
    rows = conn.execute("""
        SELECT DISTINCT DATE(created_at) AS day
        FROM saved_codes
        WHERE user_id = ?
        ORDER BY day DESC
    """, (user_id,)).fetchall()

    days = {row["day"] for row in rows}
    streak = 0
    cursor = datetime.now().date()

    while cursor.isoformat() in days:
        streak += 1
        cursor -= timedelta(days=1)

    return streak


# ---------- Pages ----------

@app.route("/")
def login_page():
    if logged_in():
        return redirect(url_for("dashboard_page"))
    return render_template("index.html")


@app.route("/dashboard")
@app.route("/contribution")
def dashboard_page():
    if not logged_in():
        return redirect(url_for("login_page"))
    return render_template("contribution.html")


@app.route("/workspace")
@app.route("/workshop")
def workspace_page():
    if not logged_in():
        return redirect(url_for("login_page"))
    return render_template("workshop.html")


@app.route("/ideas")
@app.route("/idea")
def ideas_page():
    if not logged_in():
        return redirect(url_for("login_page"))
    return render_template("idea.html")


# ---------- Authentication ----------

@app.post("/api/login")
def login():
    data = request.get_json(silent=True) or {}
    name = str(data.get("name", "")).strip()
    password = str(data.get("password", ""))

    if not name:
        return jsonify({"success": False, "message": "Enter admin name"}), 400

    if password != ADMIN_PASSWORD:
        return jsonify({"success": False, "message": "Incorrect password"}), 401

    conn = get_db_connection()
    row = conn.execute(
        "SELECT id, name FROM admin_users WHERE LOWER(name)=LOWER(?)",
        (name,)
    ).fetchone()

    if row:
        user_id, saved_name = row["id"], row["name"]
    else:
        cur = conn.execute("INSERT INTO admin_users(name) VALUES(?)", (name,))
        conn.commit()
        user_id, saved_name = cur.lastrowid, name

    conn.close()
    session.clear()
    session["user_id"] = user_id
    session["user_name"] = saved_name

    return jsonify({"success": True, "name": saved_name})


@app.get("/api/user")
def user_api():
    if not logged_in():
        return jsonify({"logged_in": False}), 401
    return jsonify({
        "logged_in": True,
        "id": session["user_id"],
        "name": session["user_name"]
    })


@app.post("/api/logout")
def logout():
    session.clear()
    return jsonify({"success": True})


# ---------- Dashboard ----------

@app.get("/api/dashboard")
def dashboard_api():
    guard = require_api_login()
    if guard:
        return guard

    uid = session["user_id"]
    conn = get_db_connection()

    total_codes = conn.execute(
        "SELECT COUNT(*) AS n FROM saved_codes WHERE user_id=?", (uid,)
    ).fetchone()["n"]

    total_seconds = conn.execute(
        "SELECT COALESCE(SUM(elapsed_seconds),0) AS n FROM coding_sessions WHERE user_id=?",
        (uid,)
    ).fetchone()["n"]

    completed_topics = conn.execute(
        "SELECT COUNT(*) AS n FROM topic_progress WHERE user_id=? AND completed=1",
        (uid,)
    ).fetchone()["n"]

    active_days = conn.execute(
        "SELECT COUNT(DISTINCT DATE(created_at)) AS n FROM saved_codes WHERE user_id=?",
        (uid,)
    ).fetchone()["n"]

    streak = active_streak(conn, uid)

    # UI metric mapping for the dashboard.
    total_commits = total_codes
    issues_resolved = completed_topics

    conn.close()
    return jsonify({
        "total_commits": total_commits,
        "active_streak": streak,
        "issues_resolved": issues_resolved,
        "active_days": active_days,
        "total_codes": total_codes,
        "total_seconds": total_seconds
    })


@app.get("/api/contributions")
def contributions_api():
    guard = require_api_login()
    if guard:
        return guard

    conn = get_db_connection()
    rows = conn.execute("""
        SELECT DATE(created_at) AS day, COUNT(*) AS count
        FROM saved_codes
        WHERE user_id=?
        GROUP BY DATE(created_at)
    """, (session["user_id"],)).fetchall()
    conn.close()

    return jsonify([dict(r) for r in rows])


@app.get("/api/activity")
def activity_api():
    guard = require_api_login()
    if guard:
        return guard

    conn = get_db_connection()
    rows = conn.execute("""
        SELECT
            saved_codes.id,
            saved_codes.title,
            saved_codes.topic,
            saved_codes.created_at,
            languages.name AS language
        FROM saved_codes
        JOIN languages ON languages.id = saved_codes.language_id
        WHERE saved_codes.user_id=?
        ORDER BY saved_codes.id DESC
        LIMIT 8
    """, (session["user_id"],)).fetchall()
    conn.close()

    return jsonify([dict(r) for r in rows])


# ---------- Languages ----------

@app.get("/api/languages")
def languages_api():
    guard = require_api_login()
    if guard:
        return guard

    conn = get_db_connection()
    rows = conn.execute("""
        SELECT
            l.*,
            (SELECT COUNT(*) FROM saved_codes s
             WHERE s.language_id=l.id AND s.user_id=?) AS saved_code_count,
            (SELECT COALESCE(SUM(cs.elapsed_seconds),0)
             FROM coding_sessions cs
             WHERE cs.language_id=l.id AND cs.user_id=?) AS total_seconds
        FROM languages l
        ORDER BY l.name COLLATE NOCASE
    """, (session["user_id"], session["user_id"])).fetchall()
    conn.close()

    return jsonify([dict(r) for r in rows])


@app.post("/api/languages")
def add_language():
    guard = require_api_login()
    if guard:
        return guard

    data = request.get_json(silent=True) or {}
    name = str(data.get("name", "")).strip()

    if not name:
        return jsonify({"success": False, "message": "Enter a language name"}), 400

    conn = get_db_connection()
    try:
        conn.execute(
            "INSERT INTO languages(name, category) VALUES(?, ?)",
            (name, "Custom Programming Language")
        )
        conn.commit()
        result = {"success": True, "message": "Language added"}
    except sqlite3.IntegrityError:
        result = {"success": False, "message": "Language already exists"}
    finally:
        conn.close()

    return jsonify(result)


# ---------- Topics ----------

@app.get("/api/topics/<int:language_id>")
def topics_api(language_id):
    guard = require_api_login()
    if guard:
        return guard

    conn = get_db_connection()
    language = conn.execute(
        "SELECT * FROM languages WHERE id=?", (language_id,)
    ).fetchone()

    if not language:
        conn.close()
        return jsonify({"success": False, "message": "Language not found"}), 404

    progress_rows = conn.execute("""
        SELECT topic, completed
        FROM topic_progress
        WHERE user_id=? AND language_id=?
    """, (session["user_id"], language_id)).fetchall()

    progress = {r["topic"]: r["completed"] for r in progress_rows}
    topics = LANGUAGE_TOPICS.get(language["name"], [
        "Basics", "Syntax", "Functions", "Practice", "Advanced"
    ])

    conn.close()
    return jsonify({
        "language": dict(language),
        "topics": [{"topic": t, "completed": progress.get(t, 0)} for t in topics]
    })


@app.post("/api/topics/update")
def update_topic():
    guard = require_api_login()
    if guard:
        return guard

    data = request.get_json(silent=True) or {}
    language_id = data.get("language_id")
    topic = str(data.get("topic", "")).strip()
    completed = 1 if data.get("completed") else 0

    if not language_id or not topic:
        return jsonify({"success": False, "message": "Invalid topic"}), 400

    conn = get_db_connection()
    conn.execute("""
        INSERT INTO topic_progress(user_id, language_id, topic, completed)
        VALUES(?, ?, ?, ?)
        ON CONFLICT(user_id, language_id, topic)
        DO UPDATE SET completed=excluded.completed
    """, (session["user_id"], language_id, topic, completed))
    conn.commit()
    conn.close()

    return jsonify({"success": True})


# ---------- Coding sessions ----------

@app.post("/api/session/start")
def start_session():
    guard = require_api_login()
    if guard:
        return guard

    data = request.get_json(silent=True) or {}
    language_id = data.get("language_id")
    if not language_id:
        return jsonify({"success": False, "message": "Language required"}), 400

    conn = get_db_connection()
    cur = conn.execute("""
        INSERT INTO coding_sessions(user_id, language_id, elapsed_seconds)
        VALUES(?, ?, 0)
    """, (session["user_id"], language_id))
    conn.commit()
    sid = cur.lastrowid
    conn.close()

    return jsonify({"success": True, "session_id": sid})


@app.post("/api/session/update")
def update_session():
    guard = require_api_login()
    if guard:
        return guard

    data = request.get_json(silent=True) or {}
    sid = data.get("session_id")
    seconds = max(0, int(data.get("elapsed_seconds", 0)))

    if not sid:
        return jsonify({"success": False, "message": "Session required"}), 400

    conn = get_db_connection()
    conn.execute("""
        UPDATE coding_sessions
        SET elapsed_seconds=?, updated_at=CURRENT_TIMESTAMP
        WHERE id=? AND user_id=?
    """, (seconds, sid, session["user_id"]))
    conn.commit()
    conn.close()

    return jsonify({"success": True})


# ---------- Saved code ----------

@app.post("/api/code/save")
def save_code():
    guard = require_api_login()
    if guard:
        return guard

    data = request.get_json(silent=True) or {}
    language_id = data.get("language_id")
    title = str(data.get("title", "Untitled Code")).strip() or "Untitled Code"
    topic = str(data.get("topic", "")).strip()
    code = str(data.get("code", ""))

    if not language_id or not code.strip():
        return jsonify({"success": False, "message": "Language and code are required"}), 400

    conn = get_db_connection()
    cur = conn.execute("""
        INSERT INTO saved_codes(user_id, language_id, topic, title, code)
        VALUES(?, ?, ?, ?, ?)
    """, (session["user_id"], language_id, topic, title, code))
    conn.commit()
    code_id = cur.lastrowid
    conn.close()

    return jsonify({"success": True, "code_id": code_id, "message": "Code saved successfully"})


@app.get("/api/code/list/<int:language_id>")
def code_list(language_id):
    guard = require_api_login()
    if guard:
        return guard

    conn = get_db_connection()
    rows = conn.execute("""
        SELECT id, title, topic, code, created_at
        FROM saved_codes
        WHERE user_id=? AND language_id=?
        ORDER BY id DESC
    """, (session["user_id"], language_id)).fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])


@app.delete("/api/code/<int:code_id>")
def delete_code(code_id):
    guard = require_api_login()
    if guard:
        return guard

    conn = get_db_connection()
    conn.execute(
        "DELETE FROM saved_codes WHERE id=? AND user_id=?",
        (code_id, session["user_id"])
    )
    conn.commit()
    conn.close()
    return jsonify({"success": True})


# ---------- Flowcharts ----------

@app.get("/api/flow")
def flow_list():
    guard = require_api_login()
    if guard:
        return guard

    conn = get_db_connection()
    rows = conn.execute("""
        SELECT *
        FROM flow_diagrams
        WHERE user_id=?
        ORDER BY updated_at DESC
    """, (session["user_id"],)).fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])


@app.post("/api/flow/save")
def flow_save():
    guard = require_api_login()
    if guard:
        return guard

    data = request.get_json(silent=True) or {}
    title = str(data.get("title", "My Flowchart")).strip() or "My Flowchart"
    diagram_data = data.get("diagram_data", "[]")

    conn = get_db_connection()
    conn.execute("""
        INSERT INTO flow_diagrams(user_id, title, diagram_data, updated_at)
        VALUES(?, ?, ?, CURRENT_TIMESTAMP)
        ON CONFLICT(user_id, title)
        DO UPDATE SET
            diagram_data=excluded.diagram_data,
            updated_at=CURRENT_TIMESTAMP
    """, (session["user_id"], title, diagram_data))
    conn.commit()
    conn.close()

    return jsonify({"success": True, "message": "Flowchart saved"})


@app.delete("/api/flow/<int:flow_id>")
def flow_delete(flow_id):
    guard = require_api_login()
    if guard:
        return guard

    conn = get_db_connection()
    conn.execute(
        "DELETE FROM flow_diagrams WHERE id=? AND user_id=?",
        (flow_id, session["user_id"])
    )
    conn.commit()
    conn.close()
    return jsonify({"success": True})


if __name__ == "__main__":
    app.run(debug=True)
