# app.py
import os
from flask import Flask, request, redirect, session, url_for, make_response
from markupsafe import escape
import sys

# Wczytujemy wartości z ENV — BEZ POLEGANIA na stałych w kodzie.
VALID_USERNAME = os.environ.get("CTF_VALID_USERNAME")
VALID_PASSWORD = os.environ.get("CTF_VALID_PASSWORD")
SERVER_FLAG = os.environ.get("CTF_SERVER_FLAG")
APP_SECRET = os.environ.get("FLASK_APP_SECRET")

if not (VALID_USERNAME and VALID_PASSWORD and SERVER_FLAG):
    sys.stderr.write(
        "ERROR: brak wymaganych zmiennych srodowiskowych.\n"
        "Ustaw CTF_VALID_USERNAME, CTF_VALID_PASSWORD oraz CTF_SERVER_FLAG przed uruchomieniem.\n"
    )
    sys.exit(1)

# Jesli nie ustawiono APP_SECRET, generujemy tymczasowy ale dokumentujemy, ze lepiej ustawic go recznie.
if not APP_SECRET:
    import secrets
    APP_SECRET = secrets.token_urlsafe(32)
    sys.stderr.write("WARNING: FLASK_APP_SECRET nie ustawiony — uzywany tymczasowy sekret sesji.\n")

app = Flask(__name__, static_folder='static', static_url_path='/static')
app.secret_key = APP_SECRET

@app.route("/")
def index():
    """Strona glowna z formularzem logowania."""
    with open('templates/index.html', 'rb') as f:
        data = f.read()
    resp = make_response(data)
    resp.headers['Content-Type'] = 'text/html; charset=utf-8'
    return resp

@app.route("/login", methods=["POST"])
def login():
    """Endpoint logowania — sprawdza dane w zmiennych srodowiskowych."""
    username = request.form.get("username", "")
    password = request.form.get("password", "")

    if username == VALID_USERNAME and password == VALID_PASSWORD:
        session['logged_in'] = True
        session['user'] = username
        return redirect(url_for('secret'))
    else:
        return redirect(url_for('index') + "?error=1")

@app.route("/secret")
def secret():
    """Sekretna strona dostepna tylko po zalogowaniu."""
    if not session.get('logged_in'):
        return redirect(url_for('index'))
    user = escape(session.get('user', ''))
    flag = SERVER_FLAG
    html = f"""<!doctype html>
<html lang="pl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>SecureBank - Sekret</title>
<link rel="stylesheet" href="/static/style.css">
</head>
<body>
  <div class="login-container">
    <h1>Dostep przyznany</h1>
    <p>Witaj, {user}. Pomyslnie zalogowano do ukrytej sekcji.</p>
    <div class="flag-box">
      <h2>Druga czesc flagi CTF:</h2>
      <pre style="font-size:18px; font-weight:600;">{flag}</pre>
    </div>
    <p><a href="{url_for('logout')}">Wyloguj</a></p>
  </div>
</body>
</html>"""
    resp = make_response(html)
    resp.headers['Content-Type'] = 'text/html; charset=utf-8'
    return resp

@app.route("/logout")
def logout():
    """Wylogowanie uzytkownika."""
    session.clear()
    return redirect(url_for('index'))

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
