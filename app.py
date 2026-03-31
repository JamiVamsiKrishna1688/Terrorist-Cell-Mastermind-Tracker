from flask import Flask, render_template, request, session, jsonify, redirect, url_for
import sqlite3
import os
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "supersecretkey123"

# Optional cookie safety
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'

# ===============================
# DATABASE SETUP
# ===============================
DB_PATH = os.path.join(os.path.dirname(__file__), 'users.db')

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('CREATE TABLE IF NOT EXISTS users (username TEXT PRIMARY KEY, password TEXT)')
    conn.commit()
    conn.close()

init_db()

def check_login(username, password):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('SELECT password FROM users WHERE username=?', (username,))
    row = c.fetchone()
    conn.close()
    if row and check_password_hash(row[0], password):
        return True
    return False

def add_user(username, password):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    try:
        hashed = generate_password_hash(password)
        c.execute('INSERT INTO users VALUES (?, ?)', (username, hashed))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()


# ===============================
# INVESTIGATION LOGIC
# ===============================
def build_network(connections):
    network = {}
    for a, b in connections:
        network.setdefault(a, set()).add(b)
        network.setdefault(b, set()).add(a)
    return network

def find_mastermind(network):
    return max(network, key=lambda x: len(network[x])) if network else None

def explore_cell(person, network, visited):
    visited.add(person)
    cell = [person]
    for member in network.get(person, []):
        if member not in visited:
            cell.extend(explore_cell(member, network, visited))
    return cell

def find_terror_cells(network):
    visited = set()
    cells = []
    for person in network:
        if person not in visited:
            group = explore_cell(person, network, visited)
            cells.append(group)
    return cells

def find_accomplices(leader, network):
    return list(network.get(leader, [])) if leader in network else []

def find_isolated(network):
    return [x for x in network if len(network[x]) == 0]

def find_cross_links(cells):
    cross_links = []
    for i in range(len(cells)):
        for j in range(i + 1, len(cells)):
            common = set(cells[i]) & set(cells[j])
            if common:
                cross_links.append((i + 1, j + 1, list(common)))
    return cross_links


# ===============================
# ROUTES
# ===============================
@app.route('/')
def home():
    session.pop('username', None)
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    if check_login(username, password):
        session['username'] = username
        return jsonify({"success": True})
    else:
        return jsonify({"error": "INVALID CREDENTIALS"}), 400

@app.route('/signup', methods=['POST'])
def signup():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    if add_user(username, password):
        session['username'] = username
        return jsonify({"success": True})
    else:
        return jsonify({"error": "USERNAME ALREADY EXISTS"}), 400

@app.route('/index', methods=['GET', 'POST'])
def index():
    if 'username' not in session:
        return redirect(url_for('home'))

    report = None
    if request.method == 'POST':
        raw_connections = request.form['connections'].strip().split('\n')
        connections = []
        for line in raw_connections:
            parts = line.strip().split()
            if len(parts) == 2:
                connections.append(tuple(parts))

        suspect = request.form['suspect'].strip()
        if not suspect:
            report = {"error": "Please enter a suspect name."}
            return render_template('index.html', report=report)

        network = build_network(connections)
        mastermind = find_mastermind(network)
        accomplices = find_accomplices(mastermind, network) if mastermind else []
        isolated = find_isolated(network)
        cells = find_terror_cells(network)
        cross_links = find_cross_links(cells)

        report = {
            'mastermind': mastermind,
            'suspect': suspect,
            'related': list(network.get(suspect, [])),
            'accomplices': accomplices,
            'isolated': isolated,
            'cells': cells,
            'cross_links': cross_links,
            'time': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

    return render_template('index.html', report=report)

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('home'))


# ===============================
# MAIN ENTRY
# ===============================
if __name__ == "__main__":
    app.run(debug=True)
