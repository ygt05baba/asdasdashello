
from flask import Flask, render_template_string, request, redirect, url_for, session, flash
import mysql.connector
from datetime import datetime, timedelta
from functools import wraps

app = Flask(__name__)
app.secret_key = 'gilisifrecokgizli'


def get_db():
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='!?Galileist_ateist05!?',
        database='library_system'
    )


def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please log in to continue.', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated

def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        if session.get('role') != 'admin':
            flash('Admin access required.', 'danger')
            return redirect(url_for('home'))
        return f(*args, **kwargs)
    return decorated



BASE_STYLE = """
<style>
  @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;700;900&family=Source+Sans+3:wght@300;400;600&display=swap');

  *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

  :root {
    --bg: #0f0e0d;
    --surface: #1a1816;
    --surface2: #242220;
    --gold: #c9a84c;
    --gold-light: #e8c97a;
    --cream: #f5f0e8;
    --text: #e8e2d9;
    --text-muted: #9a9088;
    --red: #c0392b;
    --green: #27ae60;
    --border: rgba(201,168,76,0.2);
  }

  body {
    font-family: 'Source Sans 3', sans-serif;
    background: var(--bg);
    color: var(--text);
    min-height: 100vh;
    line-height: 1.6;
  }

  
  nav {
    background: var(--surface);
    border-bottom: 1px solid var(--border);
    padding: 0 2rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
    height: 64px;
    position: sticky;
    top: 0;
    z-index: 100;
  }
  .nav-brand {
    font-family: 'Playfair Display', serif;
    font-size: 1.4rem;
    color: var(--gold);
    text-decoration: none;
    letter-spacing: 1px;
  }
  .nav-links { display: flex; gap: 0.5rem; align-items: center; }
  .nav-links a {
    color: var(--text-muted);
    text-decoration: none;
    padding: 0.4rem 1rem;
    border-radius: 4px;
    font-size: 0.9rem;
    transition: all 0.2s;
  }
  .nav-links a:hover { color: var(--gold); background: rgba(201,168,76,0.08); }
  .nav-links a.active { color: var(--gold); }
  .nav-badge {
    background: var(--gold);
    color: #000;
    padding: 0.3rem 0.8rem;
    border-radius: 4px;
    font-weight: 600;
    font-size: 0.85rem;
  }

  
  .container { max-width: 1100px; margin: 0 auto; padding: 2rem 1.5rem; }

  /* FLASH MESSAGES */
  .flash { padding: 0.8rem 1.2rem; border-radius: 6px; margin-bottom: 1rem; font-size: 0.9rem; }
  .flash.success { background: rgba(39,174,96,0.15); border: 1px solid rgba(39,174,96,0.4); color: #2ecc71; }
  .flash.danger  { background: rgba(192,57,43,0.15);  border: 1px solid rgba(192,57,43,0.4);  color: #e74c3c; }
  .flash.warning { background: rgba(201,168,76,0.15); border: 1px solid rgba(201,168,76,0.4); color: var(--gold); }
  .flash.info    { background: rgba(52,152,219,0.15); border: 1px solid rgba(52,152,219,0.4); color: #3498db; }

  
  .btn {
    display: inline-block;
    padding: 0.55rem 1.4rem;
    border-radius: 4px;
    font-family: 'Source Sans 3', sans-serif;
    font-size: 0.9rem;
    font-weight: 600;
    cursor: pointer;
    border: none;
    text-decoration: none;
    transition: all 0.2s;
  }
  .btn-gold    { background: var(--gold); color: #000; }
  .btn-gold:hover { background: var(--gold-light); }
  .btn-outline { background: transparent; border: 1px solid var(--gold); color: var(--gold); }
  .btn-outline:hover { background: rgba(201,168,76,0.1); }
  .btn-danger  { background: var(--red); color: #fff; }
  .btn-danger:hover { background: #e74c3c; }
  .btn-sm { padding: 0.3rem 0.8rem; font-size: 0.82rem; }

  
  .card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 1.5rem;
  }

  
  .form-group { margin-bottom: 1.2rem; }
  label { display: block; margin-bottom: 0.4rem; color: var(--text-muted); font-size: 0.88rem; font-weight: 600; letter-spacing: 0.5px; text-transform: uppercase; }
  input, select, textarea {
    width: 100%;
    background: var(--surface2);
    border: 1px solid rgba(255,255,255,0.1);
    color: var(--text);
    padding: 0.7rem 1rem;
    border-radius: 5px;
    font-family: 'Source Sans 3', sans-serif;
    font-size: 0.95rem;
    transition: border 0.2s;
  }
  input:focus, select:focus, textarea:focus {
    outline: none;
    border-color: var(--gold);
  }
  select option { background: var(--surface2); }

  
  table { width: 100%; border-collapse: collapse; }
  th {
    background: var(--surface2);
    color: var(--gold);
    font-size: 0.8rem;
    font-weight: 600;
    letter-spacing: 1px;
    text-transform: uppercase;
    padding: 0.8rem 1rem;
    text-align: left;
  }
  td { padding: 0.85rem 1rem; border-bottom: 1px solid rgba(255,255,255,0.04); font-size: 0.92rem; vertical-align: middle; }
  tr:last-child td { border-bottom: none; }
  tr:hover td { background: rgba(255,255,255,0.02); }

  
  .badge { display: inline-block; padding: 0.2rem 0.6rem; border-radius: 3px; font-size: 0.78rem; font-weight: 600; }
  .badge-green { background: rgba(39,174,96,0.2); color: #2ecc71; }
  .badge-red   { background: rgba(192,57,43,0.2);  color: #e74c3c; }
  .badge-gold  { background: rgba(201,168,76,0.2); color: var(--gold); }
  .badge-blue  { background: rgba(52,152,219,0.2); color: #3498db; }

  
  .page-title { font-family: 'Playfair Display', serif; font-size: 2rem; color: var(--cream); margin-bottom: 0.3rem; }
  .page-subtitle { color: var(--text-muted); font-size: 0.95rem; margin-bottom: 2rem; }


  .divider { border: none; border-top: 1px solid var(--border); margin: 1.5rem 0; }

  
  .grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 1.5rem; }
  @media(max-width:640px){ .grid-2 { grid-template-columns: 1fr; } }

  
  .search-bar { display: flex; gap: 0.8rem; margin-bottom: 1.5rem; }
  .search-bar input { flex: 1; }

  
  .empty { text-align: center; padding: 3rem; color: var(--text-muted); }
  .empty-icon { font-size: 3rem; margin-bottom: 1rem; }
</style>
"""

def nav_html():
    logged_in = 'user_id' in session
    role = session.get('role', '')
    username = session.get('username', '')
    links = ''
    if logged_in:
        links += f'<a href="{url_for("books")}">📚 Books</a>'
        if role == 'admin':
            links += f'<a href="{url_for("add_book")}">➕ Add Book</a>'
            links += f'<a href="{url_for("all_loans")}">📋 All Loans</a>'
        else:
            links += f'<a href="{url_for("my_loans")}">My Loans</a>'
        links += f'<span class="nav-badge">👤 {username}</span>'
        links += f'<a href="{url_for("logout")}">Logout</a>'
    else:
        links += f'<a href="{url_for("login")}">Login</a>'
    return f'''
    <nav>
      <a class="nav-brand" href="{url_for("home")}">📖 LibraryMS</a>
      <div class="nav-links">{links}</div>
    </nav>'''

def flash_html(messages):
    html = ''
    for cat, msg in messages:
        cat = cat if cat != 'message' else 'info'
        html += f'<div class="flash {cat}">{msg}</div>'
    return html

def base_page(title, content):
    msgs = flash_html(session.pop('_flashes', []) if '_flashes' in session else [])
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} — LibraryMS</title>
  {BASE_STYLE}
</head>
<body>
  {nav_html()}
  <div class="container">
    {msgs}
    {content}
  </div>
</body>
</html>'''


@app.route('/')
def home():
    content = '''
    <div style="padding: 3rem 0 2rem;">
      <p style="color:var(--gold);font-size:0.9rem;letter-spacing:3px;text-transform:uppercase;margin-bottom:0.8rem;">Welcome to</p>
      <h1 style="font-family:'Playfair Display',serif;font-size:3.2rem;color:var(--cream);line-height:1.1;margin-bottom:1rem;">
        The Library<br><span style="color:var(--gold);">Management System</span>
      </h1>
      <p style="color:var(--text-muted);max-width:560px;font-size:1.05rem;margin-bottom:2.5rem;">
        A curated space for knowledge. Browse our collection, loan books, and manage your reading journey — all in one place.
      </p>
    '''
    if 'user_id' not in session:
        content += f'''
      <a href="{url_for('login')}" class="btn btn-gold" style="margin-right:1rem;">Login to Browse</a>
      <a href="{url_for('register')}" class="btn btn-outline">Create Account</a>
        '''
    else:
        content += f'''<a href="{url_for('books')}" class="btn btn-gold">Browse Books →</a>'''

    content += '''
    </div>
    <hr class="divider">
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:1.5rem;margin-top:2rem;">

      <div class="card">
        <div style="font-size:2rem;margin-bottom:1rem;">📚</div>
        <h3 style="font-family:'Playfair Display',serif;color:var(--cream);margin-bottom:0.6rem;">Our Collection</h3>
        <p style="color:var(--text-muted);font-size:0.93rem;">
          We house thousands of books across all genres — from timeless classics to modern masterpieces.
          Every book is catalogued with full details so you can find exactly what you're looking for.
        </p>
      </div>

      <div class="card">
        <div style="font-size:2rem;margin-bottom:1rem;">🔖</div>
        <h3 style="font-family:'Playfair Display',serif;color:var(--cream);margin-bottom:0.6rem;">Easy Loaning</h3>
        <p style="color:var(--text-muted);font-size:0.93rem;">
          Loan any available book with a single click. Track your active loans, due dates, and borrowing history
          all from your personal dashboard.
        </p>
      </div>

      <div class="card">
        <div style="font-size:2rem;margin-bottom:1rem;">🏛️</div>
        <h3 style="font-family:'Playfair Display',serif;color:var(--cream);margin-bottom:0.6rem;">A Note from Us</h3>
        <p style="color:var(--text-muted);font-size:0.93rem;">
          Books are the mirrors of the soul. This library was built with the belief that access to knowledge
          should be simple, elegant, and available to everyone in our community.
        </p>
      </div>

    </div>
    '''
    return base_page('Home', content)


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
        try:
            db = get_db()
            cursor = db.cursor(dictionary=True)
            cursor.execute('SELECT * FROM users WHERE username=%s AND password=%s', (username, password))
            user = cursor.fetchone()
            db.close()
            if user:
                session['user_id'] = user['id']
                session['username'] = user['username']
                session['role'] = user['role']
                flash(f'Welcome back, {user["username"]}!', 'success')
                return redirect(url_for('home'))
            else:
                flash('Invalid username or password.', 'danger')
        except Exception as e:
            flash(f'Database error: {e}', 'danger')

    content = f'''
    <div style="max-width:420px;margin:4rem auto;">
      <h1 class="page-title" style="text-align:center;margin-bottom:0.3rem;">Sign In</h1>
      <p style="text-align:center;color:var(--text-muted);margin-bottom:2rem;">Access your library account</p>
      <div class="card">
        <form method="POST">
          <div class="form-group">
            <label>Username</label>
            <input type="text" name="username" placeholder="Enter your username" required autofocus>
          </div>
          <div class="form-group">
            <label>Password</label>
            <input type="password" name="password" placeholder="Enter your password" required>
          </div>
          <button class="btn btn-gold" type="submit" style="width:100%;padding:0.75rem;">Login</button>
        </form>
        <hr class="divider">
        <p style="text-align:center;color:var(--text-muted);font-size:0.9rem;">
          Don't have an account? <a href="{url_for('register')}" style="color:var(--gold);">Register HERE</a>
        </p>
      </div>
    </div>
    '''
    return base_page('Login', content)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
        role     = request.form.get('role', 'member')
        if not username or not password:
            flash('All fields are required.', 'danger')
        else:
            try:
                db = get_db()
                cursor = db.cursor()
                cursor.execute('SELECT id FROM users WHERE username=%s', (username,))
                if cursor.fetchone():
                    flash('Username already taken.', 'danger')
                else:
                    cursor.execute('INSERT INTO users (username, password, role) VALUES (%s,%s,%s)',
                                   (username, password, role))
                    db.commit()
                    db.close()
                    flash('Account created! Please log in.', 'success')
                    return redirect(url_for('login'))
                db.close()
            except Exception as e:
                flash(f'Error: {e}', 'danger')

    content = f'''
    <div style="max-width:420px;margin:4rem auto;">
      <h1 class="page-title" style="text-align:center;margin-bottom:0.3rem;">Register</h1>
      <p style="text-align:center;color:var(--text-muted);margin-bottom:2rem;">Create your library account</p>
      <div class="card">
        <form method="POST">
          <div class="form-group">
            <label>Username</label>
            <input type="text" name="username" placeholder="Choose a username" required autofocus>
          </div>
          <div class="form-group">
            <label>Password</label>
            <input type="password" name="password" placeholder="Choose a password" required>
          </div>
          <div class="form-group">
            <label>Account Type</label>
            <select name="role">
              <option value="member">Member</option>
              <option value="user">User</option>
            </select>
          </div>
          <button class="btn btn-gold" type="submit" style="width:100%;padding:0.75rem;">Create Account</button>
        </form>
        <hr class="divider">
        <p style="text-align:center;color:var(--text-muted);font-size:0.9rem;">
          Already have an account? <a href="{url_for('login')}" style="color:var(--gold);">Login here</a>
        </p>
      </div>
    </div>
    '''
    return base_page('Register', content)

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out.', 'info')
    return redirect(url_for('home'))


@app.route('/books')
@login_required
def books():
    search = request.args.get('q', '').strip()
    genre_filter = request.args.get('genre', '').strip()
    try:
        db = get_db()
        cursor = db.cursor(dictionary=True)

        query = 'SELECT * FROM books WHERE 1=1'
        params = []
        if search:
            query += ' AND (title LIKE %s OR author LIKE %s)'
            params += [f'%{search}%', f'%{search}%']
        if genre_filter:
            query += ' AND genre=%s'
            params.append(genre_filter)
        query += ' ORDER BY title'
        cursor.execute(query, params)
        book_list = cursor.fetchall()

        cursor.execute('SELECT DISTINCT genre FROM books ORDER BY genre')
        genres = [r['genre'] for r in cursor.fetchall() if r['genre']]
        db.close()
    except Exception as e:
        flash(f'Database error: {e}', 'danger')
        book_list = []
        genres = []

    is_admin = session.get('role') == 'admin'

    rows = ''
    for b in book_list:
        avail = b.get('available', 1)
        badge = '<span class="badge badge-green">Available</span>' if avail else '<span class="badge badge-red">Loaned</span>'
        actions = ''
        if is_admin:
            actions = f'''
              <a href="{url_for('edit_book', book_id=b['id'])}" class="btn btn-outline btn-sm">Edit</a>&nbsp;
              <form method="POST" action="{url_for('delete_book', book_id=b['id'])}" style="display:inline;"
                onsubmit="return confirm('Delete this book?')">
                <button class="btn btn-danger btn-sm" type="submit">Delete</button>
              </form>'''
        else:
            if avail:
                actions = f'<form method="POST" action="{url_for("loan_book", book_id=b["id"])}"><button class="btn btn-gold btn-sm" type="submit">Loan</button></form>'
            else:
                actions = '<span style="color:var(--text-muted);font-size:0.85rem;">Unavailable</span>'

        rows += f'''<tr>
          <td><strong style="color:var(--cream)">{b["title"]}</strong></td>
          <td>{b["author"]}</td>
          <td>{b.get("year","—")}</td>
          <td><span class="badge badge-blue">{b.get("genre","—")}</span></td>
          <td>{badge}</td>
          <td>{actions}</td>
        </tr>'''

    if not rows:
        rows = '<tr><td colspan="6"><div class="empty"><div class="empty-icon">📭</div>No books found.</div></td></tr>'

    genre_opts = '<option value="">All Genres</option>'
    for g in genres:
        sel = 'selected' if g == genre_filter else ''
        genre_opts += f'<option value="{g}" {sel}>{g}</option>'

    admin_btn = f'<a href="{url_for("add_book")}" class="btn btn-gold" style="white-space:nowrap;">➕ Add Book</a>' if is_admin else ''

    content = f'''
    <h1 class="page-title">Book Collection</h1>
    <p class="page-subtitle">Browse and manage the library catalogue</p>

    <form method="GET" style="display:flex;gap:0.8rem;flex-wrap:wrap;margin-bottom:1.5rem;align-items:flex-end;">
      <div style="flex:1;min-width:180px;">
        <input type="text" name="q" placeholder="Search by title or author..." value="{search}">
      </div>
      <div>
        <select name="genre">{genre_opts}</select>
      </div>
      <button class="btn btn-outline" type="submit">Search</button>
      <a href="{url_for('books')}" class="btn btn-outline">Reset</a>
      {admin_btn}
    </form>

    <div class="card" style="padding:0;overflow:hidden;">
      <table>
        <thead>
          <tr>
            <th>Title</th><th>Author</th><th>Year</th><th>Genre</th><th>Status</th><th>Action</th>
          </tr>
        </thead>
        <tbody>{rows}</tbody>
      </table>
    </div>
    '''
    return base_page('Books', content)


@app.route('/loan/<int:book_id>', methods=['POST'])
@login_required
def loan_book(book_id):
    try:
        db = get_db()
        cursor = db.cursor(dictionary=True)
        cursor.execute('SELECT * FROM books WHERE id=%s', (book_id,))
        book = cursor.fetchone()
        if not book or not book.get('available', 1):
            flash('Book is not available.', 'danger')
        else:
            due = (datetime.now() + timedelta(days=14)).strftime('%Y-%m-%d')
            cursor.execute(
                'INSERT INTO loans (book_id, due_date, returned) VALUES (%s, %s, %s)',
                (book_id, due, 0)
            )
            cursor.execute('UPDATE books SET available=0 WHERE id=%s', (book_id,))
            db.commit()
            flash(f'"{book["title"]}" loaned successfully! Due: {due}', 'success')
        db.close()
    except Exception as e:
        flash(f'Error: {e}', 'danger')
    return redirect(url_for('books'))


@app.route('/myloans')
@login_required
def my_loans():
    try:
        db = get_db()
        cursor = db.cursor(dictionary=True)
        cursor.execute('''
            SELECT l.id, b.title, b.author, l.due_date, l.returned, l.book_id
            FROM loans l
            JOIN books b ON l.book_id = b.id
            ORDER BY l.returned ASC, l.due_date ASC
        ''')
        loan_list = cursor.fetchall()
        db.close()
    except Exception as e:
        flash(f'Error: {e}', 'danger')
        loan_list = []

    rows = ''
    today = datetime.now().date()
    for l in loan_list:
        due = l['due_date']
        if hasattr(due, 'strftime'):
            due_str = due.strftime('%Y-%m-%d')
            due_date = due
        else:
            due_str = str(due)
            try: due_date = datetime.strptime(due_str, '%Y-%m-%d').date()
            except: due_date = today

        if l['returned']:
            status = '<span class="badge badge-green">Returned</span>'
            action = ''
        else:
            overdue = due_date < today
            status = '<span class="badge badge-red">Overdue</span>' if overdue else '<span class="badge badge-gold">Active</span>'
            action = f'''<form method="POST" action="{url_for('return_book', loan_id=l['id'])}">
              <button class="btn btn-outline btn-sm" type="submit">Return</button>
            </form>'''

        rows += f'''<tr>
          <td><strong style="color:var(--cream)">{l["title"]}</strong></td>
          <td>{l["author"]}</td>
          <td>{due_str}</td>
          <td>{status}</td>
          <td>{action}</td>
        </tr>'''

    if not rows:
        rows = '<tr><td colspan="5"><div class="empty"><div class="empty-icon">🔖</div>No loans yet. <a href="' + url_for('books') + '" style="color:var(--gold)">Browse books →</a></div></td></tr>'

    content = f'''
    <h1 class="page-title">My Loans</h1>
    <p class="page-subtitle">Track your borrowed books and due dates</p>
    <div class="card" style="padding:0;overflow:hidden;">
      <table>
        <thead>
          <tr><th>Title</th><th>Author</th><th>Due Date</th><th>Status</th><th>Action</th></tr>
        </thead>
        <tbody>{rows}</tbody>
      </table>
    </div>
    '''
    return base_page('My Loans', content)

@app.route('/return/<int:loan_id>', methods=['POST'])
@login_required
def return_book(loan_id):
    try:
        db = get_db()
        cursor = db.cursor(dictionary=True)
        cursor.execute('SELECT * FROM loans WHERE id=%s', (loan_id,))
        loan = cursor.fetchone()
        if loan:
            cursor.execute('UPDATE loans SET returned=1 WHERE id=%s', (loan_id,))
            cursor.execute('UPDATE books SET available=1 WHERE id=%s', (loan['book_id'],))
            db.commit()
            flash('Book returned successfully!', 'success')
        db.close()
    except Exception as e:
        flash(f'Error: {e}', 'danger')
    return redirect(url_for('my_loans'))


@app.route('/admin/loans')
@admin_required
def all_loans():
    try:
        db = get_db()
        cursor = db.cursor(dictionary=True)
        cursor.execute('''
            SELECT l.id, b.title, b.author, l.due_date, l.returned
            FROM loans l
            JOIN books b ON l.book_id = b.id
            ORDER BY l.returned ASC, l.due_date ASC
        ''')
        loan_list = cursor.fetchall()
        db.close()
    except Exception as e:
        flash(f'Error: {e}', 'danger')
        loan_list = []

    rows = ''
    today = datetime.now().date()
    for l in loan_list:
        due = l['due_date']
        if hasattr(due, 'strftime'):
            due_str = due.strftime('%Y-%m-%d')
            due_date = due
        else:
            due_str = str(due)
            try: due_date = datetime.strptime(due_str, '%Y-%m-%d').date()
            except: due_date = today

        if l['returned']:
            status = '<span class="badge badge-green">Returned</span>'
        else:
            overdue = due_date < today
            status = '<span class="badge badge-red">Overdue</span>' if overdue else '<span class="badge badge-gold">Active</span>'

        rows += f'''<tr>
          <td>{l["id"]}</td>
          <td><strong style="color:var(--cream)">{l["title"]}</strong></td>
          <td>{l["author"]}</td>
          <td>{due_str}</td>
          <td>{status}</td>
        </tr>'''

    if not rows:
        rows = '<tr><td colspan="5"><div class="empty"><div class="empty-icon">📋</div>No loans yet.</div></td></tr>'

    content = f'''
    <h1 class="page-title">All Loans</h1>
    <p class="page-subtitle">Complete loan history across all members</p>
    <div class="card" style="padding:0;overflow:hidden;">
      <table>
        <thead>
          <tr><th>#</th><th>Title</th><th>Author</th><th>Due Date</th><th>Status</th></tr>
        </thead>
        <tbody>{rows}</tbody>
      </table>
    </div>
    '''
    return base_page('All Loans', content)


@app.route('/admin/books/add', methods=['GET', 'POST'])
@admin_required
def add_book():
    if request.method == 'POST':
        title  = request.form.get('title', '').strip()
        author = request.form.get('author', '').strip()
        year   = request.form.get('year', '').strip()
        genre  = request.form.get('genre', '').strip()
        available = 1 if request.form.get('available') == '1' else 0
        if not title or not author:
            flash('Title and Author are required.', 'danger')
        else:
            try:
                db = get_db()
                cursor = db.cursor()
                cursor.execute(
                    'INSERT INTO books (title, author, year, genre, available) VALUES (%s,%s,%s,%s,%s)',
                    (title, author, year or None, genre or None, available)
                )
                db.commit()
                db.close()
                flash(f'"{title}" added successfully!', 'success')
                return redirect(url_for('books'))
            except Exception as e:
                flash(f'Error: {e}', 'danger')

    content = f'''
    <div style="max-width:580px;">
      <h1 class="page-title">Add New Book</h1>
      <p class="page-subtitle">Add a new title to the library collection</p>
      <div class="card">
        <form method="POST">
          <div class="form-group">
            <label>Title *</label>
            <input type="text" name="title" placeholder="Book title" required autofocus>
          </div>
          <div class="form-group">
            <label>Author *</label>
            <input type="text" name="author" placeholder="Author name" required>
          </div>
          <div class="grid-2">
            <div class="form-group">
              <label>Year</label>
              <input type="number" name="year" placeholder="e.g. 1984" min="1000" max="2099">
            </div>
            <div class="form-group">
              <label>Genre</label>
              <input type="text" name="genre" placeholder="e.g. Fiction">
            </div>
          </div>
          <div class="form-group">
            <label>Availability</label>
            <select name="available">
              <option value="1">Available</option>
              <option value="0">Not Available</option>
            </select>
          </div>
          <div style="display:flex;gap:1rem;margin-top:1rem;">
            <button class="btn btn-gold" type="submit">Add Book</button>
            <a href="{url_for('books')}" class="btn btn-outline">Cancel</a>
          </div>
        </form>
      </div>
    </div>
    '''
    return base_page('Add Book', content)


@app.route('/admin/books/edit/<int:book_id>', methods=['GET', 'POST'])
@admin_required
def edit_book(book_id):
    try:
        db = get_db()
        cursor = db.cursor(dictionary=True)

        if request.method == 'POST':
            title  = request.form.get('title', '').strip()
            author = request.form.get('author', '').strip()
            year   = request.form.get('year', '').strip()
            genre  = request.form.get('genre', '').strip()
            available = 1 if request.form.get('available') == '1' else 0
            cursor.execute(
                'UPDATE books SET title=%s, author=%s, year=%s, genre=%s, available=%s WHERE id=%s',
                (title, author, year or None, genre or None, available, book_id)
            )
            db.commit()
            db.close()
            flash('Book updated successfully!', 'success')
            return redirect(url_for('books'))

        cursor.execute('SELECT * FROM books WHERE id=%s', (book_id,))
        book = cursor.fetchone()
        db.close()
        if not book:
            flash('Book not found.', 'danger')
            return redirect(url_for('books'))
    except Exception as e:
        flash(f'Error: {e}', 'danger')
        return redirect(url_for('books'))

    avail_1 = 'selected' if book.get('available') else ''
    avail_0 = '' if book.get('available') else 'selected'

    content = f'''
    <div style="max-width:580px;">
      <h1 class="page-title">Edit Book</h1>
      <p class="page-subtitle">Update book details</p>
      <div class="card">
        <form method="POST">
          <div class="form-group">
            <label>Title *</label>
            <input type="text" name="title" value="{book['title']}" required>
          </div>
          <div class="form-group">
            <label>Author *</label>
            <input type="text" name="author" value="{book['author']}" required>
          </div>
          <div class="grid-2">
            <div class="form-group">
              <label>Year</label>
              <input type="number" name="year" value="{book.get('year') or ''}" min="1000" max="2099">
            </div>
            <div class="form-group">
              <label>Genre</label>
              <input type="text" name="genre" value="{book.get('genre') or ''}">
            </div>
          </div>
          <div class="form-group">
            <label>Availability</label>
            <select name="available">
              <option value="1" {avail_1}>Available</option>
              <option value="0" {avail_0}>Not Available</option>
            </select>
          </div>
          <div style="display:flex;gap:1rem;margin-top:1rem;">
            <button class="btn btn-gold" type="submit">Save Changes</button>
            <a href="{url_for('books')}" class="btn btn-outline">Cancel</a>
          </div>
        </form>
      </div>
    </div>
    '''
    return base_page('Edit Book', content)


@app.route('/admin/books/delete/<int:book_id>', methods=['POST'])
@admin_required
def delete_book(book_id):
    try:
        db = get_db()
        cursor = db.cursor(dictionary=True)
        cursor.execute('SELECT title FROM books WHERE id=%s', (book_id,))
        book = cursor.fetchone()
        cursor.execute('DELETE FROM loans WHERE book_id=%s', (book_id,))
        cursor.execute('DELETE FROM books WHERE id=%s', (book_id,))
        db.commit()
        db.close()
        if book:
            flash(f'"{book["title"]}" deleted.', 'success')
    except Exception as e:
        flash(f'Error: {e}', 'danger')
    return redirect(url_for('books'))


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)  