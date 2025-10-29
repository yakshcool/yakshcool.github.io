from flask import Flask, render_template, request, redirect, url_for, flash, session
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
import sqlite3
import os
import uuid
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here-change-in-production'
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def init_db():
    conn = sqlite3.connect('heritage.db')
    c = conn.cursor()


    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            unique_id TEXT UNIQUE NOT NULL,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            full_name TEXT,
            photo_path TEXT,
            birth_date TEXT,
            birth_place TEXT,
            bio TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')


    c.execute('''
        CREATE TABLE IF NOT EXISTS relationships (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ancestor_id INTEGER,
            descendant_id INTEGER,
            relationship_type TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (ancestor_id) REFERENCES users (id),
            FOREIGN KEY (descendant_id) REFERENCES users (id)
        )
    ''')

    conn.commit()
    conn.close()

init_db()

def generate_unique_id():
    """Generate a unique 8-character ID"""
    return str(uuid.uuid4())[:8].upper()

def create_user(username, email, password, full_name):
    """Create new user with unique heritage ID"""
    unique_id = generate_unique_id()
    password_hash = generate_password_hash(password)

    conn = sqlite3.connect('heritage.db')
    c = conn.cursor()
    try:
        c.execute(
            'INSERT INTO users (unique_id, username, email, password_hash, full_name) VALUES (?, ?, ?, ?, ?)',
            (unique_id, username, email, password_hash, full_name)
        )
        conn.commit()
        user_id = c.lastrowid
    except sqlite3.IntegrityError as e:
        if 'unique_id' in str(e):

            return create_user(username, email, password, full_name)
        return None, str(e)
    finally:
        conn.close()

    return user_id, unique_id

def verify_user(username, password):
    """Verify user credentials"""
    conn = sqlite3.connect('heritage.db')
    c = conn.cursor()
    c.execute('SELECT id, username, password_hash, unique_id, full_name, photo_path FROM users WHERE username = ?', (username,))
    user = c.fetchone()
    conn.close()

    if user and check_password_hash(user[2], password):
        return {
            'id': user[0],
            'username': user[1],
            'unique_id': user[3],
            'full_name': user[4],
            'photo_path': user[5]
        }
    return None

def get_user_by_unique_id(unique_id):
    """Get user by their unique heritage ID"""
    conn = sqlite3.connect('heritage.db')
    c = conn.cursor()
    c.execute('SELECT id, unique_id, username, full_name, photo_path, birth_date, birth_place, bio FROM users WHERE unique_id = ?', (unique_id,))
    user = c.fetchone()
    conn.close()

    if user:
        return {
            'id': user[0],
            'unique_id': user[1],
            'username': user[2],
            'full_name': user[3],
            'photo_path': user[4],
            'birth_date': user[5],
            'birth_place': user[6],
            'bio': user[7]
        }
    return None

def update_user_profile(user_id, full_name, birth_date, birth_place, bio, photo_path=None):
    """Update user profile information"""
    conn = sqlite3.connect('heritage.db')
    c = conn.cursor()

    if photo_path:
        c.execute('''
            UPDATE users SET full_name=?, birth_date=?, birth_place=?, bio=?, photo_path=?
            WHERE id=?
        ''', (full_name, birth_date, birth_place, bio, photo_path, user_id))
    else:
        c.execute('''
            UPDATE users SET full_name=?, birth_date=?, birth_place=?, bio=?
            WHERE id=?
        ''', (full_name, birth_date, birth_place, bio, user_id))

    conn.commit()
    conn.close()

def add_relationship(ancestor_id, descendant_id, relationship_type):
    """Add family relationship"""
    conn = sqlite3.connect('heritage.db')
    c = conn.cursor()


    c.execute('''
        SELECT id FROM relationships
        WHERE (ancestor_id=? AND descendant_id=?) OR (ancestor_id=? AND descendant_id=?)
    ''', (ancestor_id, descendant_id, descendant_id, ancestor_id))

    if c.fetchone():
        conn.close()
        return False, "Relationship already exists"

    try:
        c.execute(
            'INSERT INTO relationships (ancestor_id, descendant_id, relationship_type) VALUES (?, ?, ?)',
            (ancestor_id, descendant_id, relationship_type)
        )
        conn.commit()
        success = True
        message = "Relationship added successfully"
    except sqlite3.IntegrityError:
        success = False
        message = "Error adding relationship"
    finally:
        conn.close()

    return success, message

def get_family_connections(user_id):
    """Get all family connections for a user"""
    conn = sqlite3.connect('heritage.db')
    c = conn.cursor()


    c.execute('''
        SELECT u.id, u.unique_id, u.full_name, u.photo_path, r.relationship_type
        FROM relationships r
        JOIN users u ON r.ancestor_id = u.id
        WHERE r.descendant_id = ?
    ''', (user_id,))
    ancestors = c.fetchall()


    c.execute('''
        SELECT u.id, u.unique_id, u.full_name, u.photo_path, r.relationship_type
        FROM relationships r
        JOIN users u ON r.descendant_id = u.id
        WHERE r.ancestor_id = ?
    ''', (user_id,))
    descendants = c.fetchall()

    conn.close()

    return [
        {'id': a[0], 'unique_id': a[1], 'full_name': a[2], 'photo_path': a[3], 'relationship': a[4], 'type': 'ancestor'}
        for a in ancestors
    ] + [
        {'id': d[0], 'unique_id': d[1], 'full_name': d[2], 'photo_path': d[3], 'relationship': d[4], 'type': 'descendant'}
        for d in descendants
    ]


@app.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')
        full_name = request.form.get('full_name', '').strip()


        errors = []

        if not username:
            errors.append('Username is required')
        elif len(username) < 3:
            errors.append('Username must be at least 3 characters long')

        if not email:
            errors.append('Email is required')
        elif '@' not in email:
            errors.append('Please enter a valid email address')

        if not password:
            errors.append('Password is required')
        elif len(password) < 6:
            errors.append('Password must be at least 6 characters long')

        if password != confirm_password:
            errors.append('Passwords do not match')

        if not full_name:
            errors.append('Full name is required')


        conn = sqlite3.connect('heritage.db')
        c = conn.cursor()
        c.execute('SELECT id FROM users WHERE username = ? OR email = ?', (username, email))
        existing_user = c.fetchone()
        conn.close()

        if existing_user:
            errors.append('Username or email already exists')


        if not errors:
            user_id, unique_id = create_user(username, email, password, full_name)
            if user_id:
                flash(f'Registration successful! Your unique heritage ID is: {unique_id}', 'success')
                return redirect(url_for('login'))
            else:
                errors.append('An error occurred during registration')

        for error in errors:
            flash(error, 'error')

    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')

        errors = []

        if not username:
            errors.append('Username is required')
        if not password:
            errors.append('Password is required')

        if not errors:
            user = verify_user(username, password)
            if user:
                session['user_id'] = user['id']
                session['username'] = user['username']
                session['unique_id'] = user['unique_id']
                session['full_name'] = user['full_name']
                session['photo_path'] = user['photo_path']
                flash(f'Welcome back, {user["full_name"] or user["username"]}!', 'success')
                return redirect(url_for('dashboard'))
            else:
                errors.append('Invalid username or password')

        for error in errors:
            flash(error, 'error')

    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        flash('Please log in to access the dashboard', 'error')
        return redirect(url_for('login'))


    connections = get_family_connections(session['user_id'])

    return render_template('dashboard.html',
                         username=session['username'],
                         unique_id=session['unique_id'],
                         full_name=session['full_name'],
                         photo_path=session['photo_path'],
                         connections=connections)

@app.route('/profile', methods=['GET', 'POST'])
def profile():
    if 'user_id' not in session:
        flash('Please log in to access your profile', 'error')
        return redirect(url_for('login'))

    if request.method == 'POST':
        full_name = request.form.get('full_name', '').strip()
        birth_date = request.form.get('birth_date', '').strip()
        birth_place = request.form.get('birth_place', '').strip()
        bio = request.form.get('bio', '').strip()


        photo_path = None
        if 'photo' in request.files:
            file = request.files['photo']
            if file and file.filename != '':
                if allowed_file(file.filename):

                    file_extension = file.filename.rsplit('.', 1)[1].lower()
                    filename = f"{session['unique_id']}_{int(datetime.now().timestamp())}.{file_extension}"
                    filename = secure_filename(filename)


                    if not os.path.exists(app.config['UPLOAD_FOLDER']):
                        os.makedirs(app.config['UPLOAD_FOLDER'])


                    file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                    file.save(file_path)
                    photo_path = filename


                    session['photo_path'] = photo_path
                    flash('Profile photo uploaded successfully!', 'success')
                else:
                    flash('Invalid file type. Please upload PNG, JPG, JPEG, or GIF files only.', 'error')
                    return redirect(url_for('profile'))

        update_user_profile(session['user_id'], full_name, birth_date, birth_place, bio, photo_path)


        session['full_name'] = full_name

        flash('Profile updated successfully!', 'success')
        return redirect(url_for('profile'))


    conn = sqlite3.connect('heritage.db')
    c = conn.cursor()
    c.execute('SELECT full_name, birth_date, birth_place, bio, photo_path FROM users WHERE id = ?', (session['user_id'],))
    user_data = c.fetchone()
    conn.close()

    return render_template('profile.html',
                         full_name=user_data[0] or session.get('full_name', ''),
                         birth_date=user_data[1] or '',
                         birth_place=user_data[2] or '',
                         bio=user_data[3] or '',
                         photo_path=user_data[4] or session.get('photo_path'))

@app.route('/search', methods=['GET', 'POST'])
def search():
    if 'user_id' not in session:
        flash('Please log in to search for family members', 'error')
        return redirect(url_for('login'))

    found_user = None

    if request.method == 'POST':
        search_id = request.form.get('unique_id', '').strip().upper()

        if not search_id:
            flash('Please enter a unique ID to search', 'error')
        elif search_id == session['unique_id']:
            flash('You cannot search for yourself', 'error')
        else:
            found_user = get_user_by_unique_id(search_id)
            if not found_user:
                flash('No user found with that unique ID', 'error')

    return render_template('search.html', found_user=found_user)

@app.route('/connect/<unique_id>', methods=['GET', 'POST'])
def connect(unique_id):
    if 'user_id' not in session:
        flash('Please log in to connect with family members', 'error')
        return redirect(url_for('login'))

    target_user = get_user_by_unique_id(unique_id)

    if not target_user:
        flash('User not found', 'error')
        return redirect(url_for('search'))

    if request.method == 'POST':
        relationship_type = request.form.get('relationship_type', '').strip()

        if not relationship_type:
            flash('Please select a relationship type', 'error')
        else:
            if relationship_type == 'ascendant':
                ancestor_id = target_user['id']
                descendant_id = session['user_id']
            else:
                ancestor_id = session['user_id']
                descendant_id = target_user['id']

            success, message = add_relationship(ancestor_id, descendant_id, relationship_type)

            if success:
                flash(f'Successfully connected as {relationship_type}!', 'success')
                return redirect(url_for('dashboard'))
            else:
                flash(message, 'error')

    return render_template('connection.html', target_user=target_user)

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out successfully', 'success')
    return redirect(url_for('index'))


if not os.path.exists(app.config['UPLOAD_FOLDER']):
    os.makedirs(app.config['UPLOAD_FOLDER'])

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
