from flask import Flask, request, render_template_string, session, redirect
from werkzeug.security import check_password_hash
import sqlite3
import os
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
app = Flask(__name__)

limiter = Limiter(
    get_remote_address,
    app=app,
    default_limits=[]
)

@app.after_request
def add_security_headers(response):

    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"

    response.headers["Content-Security-Policy"] = (
        "default-src 'self'; "
        "object-src 'none'; "
        "frame-ancestors 'none'; "
        "base-uri 'self'; "
        "form-action 'self'"
    )

    response.headers["Referrer-Policy"] = (
        "strict-origin-when-cross-origin"
    )

    response.headers["Permissions-Policy"] = (
        "camera=(), microphone=(), geolocation=()"
    )

    return response


app.secret_key = os.environ.get("FLASK_SECRET_KEY")
# Flask Secret Key
app.secret_key = os.environ.get("FLASK_SECRET_KEY")

# Session Cookie Security
app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SECURE=False,
    SESSION_COOKIE_SAMESITE="Lax"
)


# Home page
@app.route("/")
def home():
    return """
    <h1>OWASP ZAP DAST Testing Lab</h1>
    <p>Welcome to the vulnerable Flask application.</p>
    <a href="/search?q=test">Search</a><br>
    <a href="/login">Login</a><br>
    <a href="/profile?name=Sharrif">Profile</a>
    """

# Secure Profile - XSS Protection
@app.route("/profile")
def profile():
    name = request.args.get("name", "Guest")

    return render_template_string(
        "<h2>Welcome {{ name }}</h2>",
        name=name
    )
# Secure SQL Query
@app.route("/search")
def search():
    query = request.args.get("q", "")

    try:
        with sqlite3.connect("lab.db") as connection:
            result = connection.execute(
                "SELECT name FROM users WHERE name = ?",
                (query,)
            ).fetchall()

    except sqlite3.Error:
        app.logger.exception("Database error during search")
        return "Search temporarily unavailable", 500

    return render_template_string(
        """
        <h2>Search Results</h2>
        <ul>
        {% for row in results %}
            <li>{{ row[0] }}</li>
        {% else %}
            <li>No results found</li>
        {% endfor %}
        </ul>
        """,
        results=result
    )
# Secure Login - Password Hash Verification
@app.route("/login", methods=["GET", "POST"])
@limiter.limit("5 per minute")
def login():

    if request.method == "POST":

        username = request.form.get("username", "")
        password = request.form.get("password", "")

        connection = sqlite3.connect("lab.db")
        connection.row_factory = sqlite3.Row

        user = connection.execute(
            "SELECT * FROM users WHERE name = ?",
            (username,)
        ).fetchone()

        connection.close()

        if user and user["password_hash"]:
            if check_password_hash(user["password_hash"], password):
                session["user"] = username
                return "Login successful!"

        return "Invalid username or password"

    return """
    <form method="POST">
        <h2>Login</h2>
        Username: <input name="username"><br><br>
        Password: <input name="password" type="password"><br><br>
        <button type="submit">Login</button>
    </form>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
