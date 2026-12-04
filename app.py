
import sqlite3
from flask import Flask, render_template, request, redirect, url_for
from analyzer.url_checker import analyze_url
from database import create_database, save_scan, clear_scan_history, delete_scan

app = Flask(__name__)

create_database()


@app.route("/", methods=["GET", "POST"])
def home():

    result = None

    if request.method == "POST":
        user_url = request.form.get("url", "").strip()

        if user_url:
            result = analyze_url(user_url)
            save_scan(result)

    return render_template("index.html", result=result)


@app.route("/history")
def history():

    connection = sqlite3.connect("linklens.db")
    connection.row_factory = sqlite3.Row

    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM scan_history
        ORDER BY scanned_at DESC, id DESC
    """)

    scans = cursor.fetchall()
    connection.close()

    return render_template("history.html", scans=scans)


@app.route("/clear-history", methods=["POST"])
def clear_history():

    clear_scan_history()

    return redirect(url_for("history"))


@app.route("/delete-scan/<int:scan_id>", methods=["POST"])
def delete_individual_scan(scan_id):

    delete_scan(scan_id)

    return redirect(url_for("history"))


@app.route("/dashboard")
def dashboard():

    connection = sqlite3.connect("linklens.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            COUNT(*),
            SUM(CASE WHEN risk_level = 'LOW' THEN 1 ELSE 0 END),
            SUM(CASE WHEN risk_level = 'MEDIUM' THEN 1 ELSE 0 END),
            SUM(CASE WHEN risk_level = 'HIGH' THEN 1 ELSE 0 END)
        FROM scan_history
    """)

    statistics = cursor.fetchone()
    connection.close()

    total_scans = statistics[0] or 0
    low_count = statistics[1] or 0
    medium_count = statistics[2] or 0
    high_count = statistics[3] or 0

    return render_template(
        "dashboard.html",
        total_scans=total_scans,
        low_count=low_count,
        medium_count=medium_count,
        high_count=high_count
    )


if __name__ == "__main__":
    app.run(debug=True)
