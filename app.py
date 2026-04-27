from flask import Flask, render_template_string, request, redirect, url_for

app = Flask(__name__)

# In-memory task store
tasks = []

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Python Todo App</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
      background: #f0f2f5;
      min-height: 100vh;
      padding: 40px 16px;
    }
    .container {
      max-width: 600px;
      margin: 0 auto;
    }
    h1 {
      font-size: 28px;
      font-weight: 700;
      color: #1a1a2e;
      margin-bottom: 24px;
      text-align: center;
      letter-spacing: -0.5px;
    }
    h1 span { color: #4361ee; }
    .add-form {
      display: flex;
      gap: 10px;
      margin-bottom: 24px;
    }
    .add-form input[type=text] {
      flex: 1;
      padding: 12px 16px;
      border: 1.5px solid #e0e0e0;
      border-radius: 10px;
      font-size: 15px;
      outline: none;
      background: #fff;
      transition: border-color 0.2s;
    }
    .add-form input[type=text]:focus { border-color: #4361ee; }
    .add-form button {
      padding: 12px 22px;
      background: #4361ee;
      color: #fff;
      border: none;
      border-radius: 10px;
      font-size: 15px;
      font-weight: 600;
      cursor: pointer;
      transition: background 0.2s;
      white-space: nowrap;
    }
    .add-form button:hover { background: #3251d4; }
    .stats {
      display: flex;
      gap: 12px;
      margin-bottom: 16px;
    }
    .stat {
      flex: 1;
      background: #fff;
      border-radius: 10px;
      padding: 12px 16px;
      text-align: center;
      border: 1px solid #e8e8e8;
    }
    .stat .num { font-size: 22px; font-weight: 700; color: #4361ee; }
    .stat .label { font-size: 12px; color: #888; margin-top: 2px; }
    .task-list { list-style: none; }
    .task-item {
      background: #fff;
      border-radius: 10px;
      padding: 14px 16px;
      margin-bottom: 10px;
      display: flex;
      align-items: center;
      gap: 12px;
      border: 1px solid #e8e8e8;
      transition: box-shadow 0.2s;
    }
    .task-item:hover { box-shadow: 0 2px 8px rgba(0,0,0,0.08); }
    .task-item.done { opacity: 0.6; }
    .task-name {
      flex: 1;
      font-size: 15px;
      color: #222;
    }
    .task-item.done .task-name {
      text-decoration: line-through;
      color: #999;
    }
    .badge-done {
      font-size: 11px;
      background: #e8f5e9;
      color: #2e7d32;
      padding: 3px 8px;
      border-radius: 20px;
      font-weight: 600;
    }
    .actions { display: flex; gap: 6px; }
    .btn-done {
      padding: 6px 12px;
      background: #e8f5e9;
      color: #2e7d32;
      border: none;
      border-radius: 6px;
      font-size: 12px;
      font-weight: 600;
      cursor: pointer;
      text-decoration: none;
      transition: background 0.15s;
    }
    .btn-done:hover { background: #c8e6c9; }
    .btn-delete {
      padding: 6px 12px;
      background: #fdecea;
      color: #c62828;
      border: none;
      border-radius: 6px;
      font-size: 12px;
      font-weight: 600;
      cursor: pointer;
      text-decoration: none;
      transition: background 0.15s;
    }
    .btn-delete:hover { background: #ffcdd2; }
    .empty {
      text-align: center;
      padding: 48px 16px;
      color: #aaa;
      background: #fff;
      border-radius: 10px;
      border: 1.5px dashed #e0e0e0;
    }
    .empty .icon { font-size: 40px; margin-bottom: 12px; }
    .empty p { font-size: 15px; }
    footer {
      text-align: center;
      margin-top: 32px;
      font-size: 12px;
      color: #bbb;
    }
  </style>
</head>
<body>
  <div class="container">
    <h1>My <span>Todo</span> List</h1>

    <!-- Stats -->
    <div class="stats">
      <div class="stat">
        <div class="num">{{ tasks|length }}</div>
        <div class="label">Total</div>
      </div>
      <div class="stat">
        <div class="num">{{ tasks|selectattr('done','equalto',False)|list|length }}</div>
        <div class="label">Pending</div>
      </div>
      <div class="stat">
        <div class="num">{{ tasks|selectattr('done','equalto',True)|list|length }}</div>
        <div class="label">Completed</div>
      </div>
    </div>

    <!-- Add Task Form -->
    <form class="add-form" method="post" action="/add">
      <input type="text" name="task" placeholder="Add a new task..." required autocomplete="off">
      <button type="submit">+ Add Task</button>
    </form>

    <!-- Task List -->
    {% if tasks %}
      <ul class="task-list">
        {% for i, t in tasks_enum %}
          <li class="task-item {{ 'done' if t.done else '' }}">
            <span class="task-name">{{ t.name }}</span>
            {% if t.done %}
              <span class="badge-done">✓ Done</span>
            {% endif %}
            <div class="actions">
              {% if not t.done %}
                <a class="btn-done" href="/done/{{ i }}">✓ Done</a>
              {% endif %}
              <a class="btn-delete" href="/delete/{{ i }}">✕ Delete</a>
            </div>
          </li>
        {% endfor %}
      </ul>
    {% else %}
      <div class="empty">
        <div class="icon">📝</div>
        <p>No tasks yet. Add one above!</p>
      </div>
    {% endif %}

    <footer>Python Todo App &mdash; Docker Compose</footer>
  </div>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML, tasks=tasks, tasks_enum=list(enumerate(tasks)))

@app.route("/add", methods=["POST"])
def add():
    name = request.form.get("task", "").strip()
    if name:
        tasks.append({"name": name, "done": False})
    return redirect(url_for("index"))

@app.route("/done/<int:i>")
def mark_done(i):
    if 0 <= i < len(tasks):
        tasks[i]["done"] = True
    return redirect(url_for("index"))

@app.route("/delete/<int:i>")
def delete(i):
    if 0 <= i < len(tasks):
        tasks.pop(i)
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
