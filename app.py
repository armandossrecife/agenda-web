import os
import sqlite3
from functools import wraps
from datetime import datetime
from flask import Flask, flash, g, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DATABASE = os.path.join(BASE_DIR, "instance", "agenda.db")

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-secret-key-troque-em-producao")
app.config["DATABASE"] = DATABASE


def get_db():
    """Abre uma conexão SQLite por requisição."""
    if "db" not in g:
        os.makedirs(os.path.dirname(app.config["DATABASE"]), exist_ok=True)
        g.db = sqlite3.connect(app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(error=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    """Cria as tabelas usando comandos SQL simples."""
    db = get_db()
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
        """
    )
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            email TEXT,
            phone TEXT,
            notes TEXT,
            created_at TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
        """
    )
    db.commit()


@app.cli.command("init-db")
def init_db_command():
    """Comando: flask --app app init-db"""
    init_db()
    print("Banco de dados inicializado com sucesso.")


def login_required(view):
    @wraps(view)
    def wrapped_view(**kwargs):
        if session.get("user_id") is None:
            flash("Faça login para acessar esta página.", "warning")
            return redirect(url_for("login"))
        return view(**kwargs)
    return wrapped_view


@app.before_request
def load_logged_in_user():
    init_db()
    user_id = session.get("user_id")
    g.user = None
    if user_id is not None:
        g.user = get_db().execute(
            "SELECT id, name, email FROM users WHERE id = ?", (user_id,)
        ).fetchone()


@app.route("/")
def index():
    if session.get("user_id"):
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        if not name or not email or not password:
            flash("Preencha todos os campos obrigatórios.", "danger")
        elif len(password) < 6:
            flash("A senha deve ter pelo menos 6 caracteres.", "danger")
        elif password != confirm_password:
            flash("A confirmação de senha não confere.", "danger")
        else:
            try:
                get_db().execute(
                    "INSERT INTO users (name, email, password_hash, created_at) VALUES (?, ?, ?, ?)",
                    (name, email, generate_password_hash(password), datetime.now().isoformat(timespec="seconds")),
                )
                get_db().commit()
                flash("Usuário cadastrado com sucesso. Agora faça login.", "success")
                return redirect(url_for("login"))
            except sqlite3.IntegrityError:
                flash("Este e-mail já está cadastrado.", "danger")

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        user = get_db().execute(
            "SELECT * FROM users WHERE email = ?", (email,)
        ).fetchone()

        if user is None or not check_password_hash(user["password_hash"], password):
            flash("E-mail ou senha inválidos.", "danger")
        else:
            session.clear()
            session["user_id"] = user["id"]
            session["user_name"] = user["name"]
            flash(f"Bem-vindo(a), {user['name']}!", "success")
            return redirect(url_for("dashboard"))

    return render_template("login.html")


@app.route("/dashboard")
@login_required
def dashboard():
    db = get_db()
    total_contacts = db.execute(
        "SELECT COUNT(*) AS total FROM contacts WHERE user_id = ?", (session["user_id"],)
    ).fetchone()["total"]
    latest_contacts = db.execute(
        "SELECT id, name, email, phone, created_at FROM contacts WHERE user_id = ? ORDER BY id DESC LIMIT 5",
        (session["user_id"],),
    ).fetchall()
    return render_template("dashboard.html", total_contacts=total_contacts, latest_contacts=latest_contacts)


@app.route("/contacts/new", methods=["GET", "POST"])
@login_required
def new_contact():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        phone = request.form.get("phone", "").strip()
        notes = request.form.get("notes", "").strip()

        if not name:
            flash("O nome do contato é obrigatório.", "danger")
        else:
            get_db().execute(
                "INSERT INTO contacts (user_id, name, email, phone, notes, created_at) VALUES (?, ?, ?, ?, ?, ?)",
                (session["user_id"], name, email, phone, notes, datetime.now().isoformat(timespec="seconds")),
            )
            get_db().commit()
            flash("Contato cadastrado com sucesso.", "success")
            return redirect(url_for("list_contacts"))

    return render_template("contact_form.html")


@app.route("/contacts")
@login_required
def list_contacts():
    search = request.args.get("q", "").strip()
    if search:
        contacts = get_db().execute(
            """
            SELECT id, name, email, phone, notes, created_at
            FROM contacts
            WHERE user_id = ? AND (name LIKE ? OR email LIKE ? OR phone LIKE ?)
            ORDER BY name ASC
            """,
            (session["user_id"], f"%{search}%", f"%{search}%", f"%{search}%"),
        ).fetchall()
    else:
        contacts = get_db().execute(
            "SELECT id, name, email, phone, notes, created_at FROM contacts WHERE user_id = ? ORDER BY name ASC",
            (session["user_id"],),
        ).fetchall()
    return render_template("contacts.html", contacts=contacts, search=search)


@app.route("/logout")
@login_required
def logout():
    session.clear()
    flash("Você saiu do sistema.", "info")
    return redirect(url_for("login"))


if __name__ == "__main__":
    with app.app_context():
        init_db()
    app.run(debug=True, host="0.0.0.0", port=5001)
