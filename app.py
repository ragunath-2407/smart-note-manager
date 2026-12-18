import os
import sqlite3
from datetime import datetime
from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS

app = Flask(__name__, static_folder='frontend', static_url_path='')
CORS(app) # Enable CORS for Netlify and local development

def get_db_path():
    """Get database path supporting Render persistent disk mount /data."""
    data_dir = os.environ.get('DATA_DIR', '.')
    if not os.path.exists(data_dir) and data_dir != '.':
        try:
            os.makedirs(data_dir, exist_ok=True)
        except Exception:
            data_dir = '.'
    db_name = app.config.get('DB_NAME', 'notes.db')
    return os.path.join(data_dir, db_name)

def init_db():
    """Initialize SQLite database and notes table with title, color, category, tags, pin, and favorite columns."""
    db_path = get_db_path()
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT DEFAULT '',
            text TEXT NOT NULL,
            color TEXT DEFAULT 'white',
            category TEXT DEFAULT 'General',
            tags TEXT DEFAULT '',
            is_pinned INTEGER DEFAULT 0,
            is_favorite INTEGER DEFAULT 0,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        )
    ''')
    
    # Safe migration for existing tables
    cursor.execute("PRAGMA table_info(notes)")
    columns = [col[1] for col in cursor.fetchall()]
    if 'title' not in columns:
        cursor.execute("ALTER TABLE notes ADD COLUMN title TEXT DEFAULT ''")
    if 'color' not in columns:
        cursor.execute("ALTER TABLE notes ADD COLUMN color TEXT DEFAULT 'white'")
    if 'category' not in columns:
        cursor.execute("ALTER TABLE notes ADD COLUMN category TEXT DEFAULT 'General'")
    if 'tags' not in columns:
        cursor.execute("ALTER TABLE notes ADD COLUMN tags TEXT DEFAULT ''")
    if 'is_pinned' not in columns:
        cursor.execute("ALTER TABLE notes ADD COLUMN is_pinned INTEGER DEFAULT 0")
    if 'is_favorite' not in columns:
        cursor.execute("ALTER TABLE notes ADD COLUMN is_favorite INTEGER DEFAULT 0")
    if 'updated_at' not in columns:
        cursor.execute("ALTER TABLE notes ADD COLUMN updated_at TEXT DEFAULT ''")
        
    conn.commit()
    conn.close()

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint for Render."""
    return jsonify({'status': 'healthy', 'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')}), 200

@app.route('/')
def index():
    """Serve the frontend index.html file."""
    return send_from_directory('frontend', 'index.html')

@app.route('/notes', methods=['GET'])
def get_notes():
    """Retrieve all saved notes ordered by pinned status, favorite status, then newest-first."""
    try:
        conn = sqlite3.connect(get_db_path())
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute('''
            SELECT id, title, text, color, category, tags, is_pinned, is_favorite, created_at, updated_at 
            FROM notes 
            ORDER BY is_pinned DESC, is_favorite DESC, id DESC
        ''')
        rows = cursor.fetchall()
        notes = []
        for row in rows:
            notes.append({
                'id': row['id'],
                'title': row['title'] or '',
                'text': row['text'],
                'color': row['color'] or 'white',
                'category': row['category'] or 'General',
                'tags': row['tags'] or '',
                'is_pinned': bool(row['is_pinned']),
                'is_favorite': bool(row['is_favorite']),
                'created_at': row['created_at'],
                'updated_at': row['updated_at'] or row['created_at']
            })
        conn.close()
        return jsonify(notes), 200
    except Exception as e:
        app.logger.error(f"Database error on GET /notes: {e}")
        return jsonify({'error': 'An internal database error occurred.'}), 500

@app.route('/notes', methods=['POST'])
def create_note():
    """Create a new note with title, color, category, tags, pin, and favorite support."""
    if not request.is_json:
        return jsonify({'error': 'Invalid JSON request.'}), 400

    data = request.get_json(silent=True)
    if data is None:
        return jsonify({'error': 'Malformed JSON data.'}), 400

    title = data.get('title', '').strip()
    text = data.get('text')
    color = data.get('color', 'white').strip() or 'white'
    category = data.get('category', 'General').strip() or 'General'
    tags = data.get('tags', '').strip()
    is_pinned = 1 if data.get('is_pinned') else 0
    is_favorite = 1 if data.get('is_favorite') else 0

    if text is None:
        return jsonify({'error': 'Note content is required.'}), 400

    if not isinstance(text, str):
        return jsonify({'error': 'Note content must be a string.'}), 400

    trimmed_text = text.strip()
    if not trimmed_text:
        return jsonify({'error': 'Note content cannot be empty or whitespace-only.'}), 400

    if len(text) > 5000:
        return jsonify({'error': 'Note exceeds maximum length of 5000 characters.'}), 400

    try:
        now_str = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        conn = sqlite3.connect(get_db_path())
        cursor = conn.cursor()
        cursor.execute(
            '''
            INSERT INTO notes (title, text, color, category, tags, is_pinned, is_favorite, created_at, updated_at) 
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''',
            (title, text, color, category, tags, is_pinned, is_favorite, now_str, now_str)
        )
        conn.commit()
        note_id = cursor.lastrowid
        conn.close()

        return jsonify({
            'id': note_id,
            'title': title,
            'text': text,
            'color': color,
            'category': category,
            'tags': tags,
            'is_pinned': bool(is_pinned),
            'is_favorite': bool(is_favorite),
            'created_at': now_str,
            'updated_at': now_str,
            'message': 'Note saved successfully.'
        }), 201

    except Exception as e:
        app.logger.error(f"Database error on POST /notes: {e}")
        return jsonify({'error': 'Failed to save note due to a database error.'}), 500

@app.route('/notes/<int:note_id>', methods=['PUT'])
def update_note(note_id):
    """Edit an existing note."""
    if not request.is_json:
        return jsonify({'error': 'Invalid JSON request.'}), 400

    data = request.get_json(silent=True)
    if data is None:
        return jsonify({'error': 'Malformed JSON data.'}), 400

    title = data.get('title', '').strip()
    text = data.get('text')
    color = data.get('color', 'white').strip() or 'white'
    category = data.get('category', 'General').strip() or 'General'
    tags = data.get('tags', '').strip()

    if text is None:
        return jsonify({'error': 'Note content is required.'}), 400

    if not isinstance(text, str):
        return jsonify({'error': 'Note content must be a string.'}), 400

    trimmed_text = text.strip()
    if not trimmed_text:
        return jsonify({'error': 'Note content cannot be empty or whitespace-only.'}), 400

    if len(text) > 5000:
        return jsonify({'error': 'Note exceeds maximum length of 5000 characters.'}), 400

    try:
        now_str = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        conn = sqlite3.connect(get_db_path())
        cursor = conn.cursor()
        
        cursor.execute('SELECT id, created_at FROM notes WHERE id = ?', (note_id,))
        row = cursor.fetchone()
        if not row:
            conn.close()
            return jsonify({'error': 'Note not found.'}), 404

        created_at = row[1]

        cursor.execute(
            '''
            UPDATE notes 
            SET title = ?, text = ?, color = ?, category = ?, tags = ?, updated_at = ? 
            WHERE id = ?
            ''',
            (title, text, color, category, tags, now_str, note_id)
        )
        conn.commit()
        conn.close()

        return jsonify({
            'id': note_id,
            'title': title,
            'text': text,
            'color': color,
            'category': category,
            'tags': tags,
            'created_at': created_at,
            'updated_at': now_str,
            'message': 'Note updated successfully.'
        }), 200

    except Exception as e:
        app.logger.error(f"Database error on PUT /notes/{note_id}: {e}")
        return jsonify({'error': 'Failed to update note due to a database error.'}), 500

@app.route('/notes/<int:note_id>', methods=['DELETE'])
def delete_note(note_id):
    """Delete a note by ID."""
    try:
        conn = sqlite3.connect(get_db_path())
        cursor = conn.cursor()
        cursor.execute('SELECT id FROM notes WHERE id = ?', (note_id,))
        if not cursor.fetchone():
            conn.close()
            return jsonify({'error': 'Note not found.'}), 404

        cursor.execute('DELETE FROM notes WHERE id = ?', (note_id,))
        conn.commit()
        conn.close()

        return jsonify({'message': 'Note deleted successfully.', 'id': note_id}), 200
    except Exception as e:
        app.logger.error(f"Database error on DELETE /notes/{note_id}: {e}")
        return jsonify({'error': 'Failed to delete note due to a database error.'}), 500

@app.route('/notes/<int:note_id>/pin', methods=['PATCH'])
def toggle_pin(note_id):
    """Toggle pin status of a note."""
    try:
        conn = sqlite3.connect(get_db_path())
        cursor = conn.cursor()
        cursor.execute('SELECT is_pinned FROM notes WHERE id = ?', (note_id,))
        row = cursor.fetchone()
        if not row:
            conn.close()
            return jsonify({'error': 'Note not found.'}), 404

        current_pin = row[0]
        new_pin = 0 if current_pin else 1

        cursor.execute('UPDATE notes SET is_pinned = ? WHERE id = ?', (new_pin, note_id))
        conn.commit()
        conn.close()

        return jsonify({
            'id': note_id,
            'is_pinned': bool(new_pin),
            'message': 'Pin status updated successfully.'
        }), 200
    except Exception as e:
        app.logger.error(f"Database error on PATCH /notes/{note_id}/pin: {e}")
        return jsonify({'error': 'Failed to update pin status due to a database error.'}), 500

@app.route('/notes/<int:note_id>/favorite', methods=['PATCH'])
def toggle_favorite(note_id):
    """Toggle favorite status of a note."""
    try:
        conn = sqlite3.connect(get_db_path())
        cursor = conn.cursor()
        cursor.execute('SELECT is_favorite FROM notes WHERE id = ?', (note_id,))
        row = cursor.fetchone()
        if not row:
            conn.close()
            return jsonify({'error': 'Note not found.'}), 404

        current_fav = row[0]
        new_fav = 0 if current_fav else 1

        cursor.execute('UPDATE notes SET is_favorite = ? WHERE id = ?', (new_fav, note_id))
        conn.commit()
        conn.close()

        return jsonify({
            'id': note_id,
            'is_favorite': bool(new_fav),
            'message': 'Favorite status updated successfully.'
        }), 200
    except Exception as e:
        app.logger.error(f"Database error on PATCH /notes/{note_id}/favorite: {e}")
        return jsonify({'error': 'Failed to update favorite status due to a database error.'}), 500

if __name__ == '__main__':
    init_db()
    port = int(os.environ.get('PORT', 3000))
    app.run(host='0.0.0.0', port=port, debug=True)
else:
    init_db()
