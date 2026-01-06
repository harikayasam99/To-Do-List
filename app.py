from flask import Flask, render_template, request, redirect, url_for, flash
from database import get_connection, init_db

app = Flask(__name__)
app.secret_key = "secret-key"

@app.route("/")
def index():
    conn = get_connection()
    tasks = conn.execute("SELECT * FROM tasks").fetchall()
    conn.close()
    return render_template("index.html", tasks=tasks)

@app.route("/add", methods=["POST"])
def add_task():
    title = request.form["title"]
    if title.strip() == "":
        flash("Task cannot be empty!", "danger")
        return redirect(url_for("index"))

    conn = get_connection()
    conn.execute("INSERT INTO tasks (title) VALUES (?)", (title,))
    conn.commit()
    conn.close()
    flash("Task added!", "success")
    return redirect(url_for("index"))

@app.route("/update/<int:id>/<status>")
def update_status(id, status):
    conn = get_connection()
    conn.execute(
        "UPDATE tasks SET status = ? WHERE id = ?",
        (status, id)
    )
    conn.commit()
    conn.close()
    flash(f"Task marked as {status}", "info")
    return redirect(url_for("index"))

@app.route("/delete/<int:id>")
def delete_task(id):
    conn = get_connection()
    conn.execute("DELETE FROM tasks WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    flash("Task deleted!", "warning")
    return redirect(url_for("index"))

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)

