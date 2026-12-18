# QuickNote – Smart Notes Manager (Advanced Colourful Notes Editor)

Capture your thoughts. Organize your ideas. Stay productive.

---

## Project Overview

**QuickNote** is an advanced, professional smart notes manager featuring a **Colour Customization System**, **Rich Text Formatting**, **Note Titles**, **Favourites**, and secure **SQLite** persistence via a Python Flask backend, hosted on **Render** with a static frontend hosted on **Netlify**.

---

## Advanced Colourful Notes Editor Features

1. **8 Predefined Pastel Colours**: Choose from White, Yellow, Green, Blue, Pink, Purple, Orange, and Grey when creating or editing notes.
2. **Colour Customization & Filtering**: Filter notes by colour instantly in real-time alongside categories and search queries.
3. **Rich Text Formatting**: Built-in toolbar supporting **Bold**, *Italic*, and <u>Underline</u> formatting.
4. **Note Titles & Descriptions**: Dedicated title input and rich description textarea with character counter.
5. **Pin & Favourite Options**: Easily pin important notes to the top or mark them as favourites.
6. **Database Persistence**: All note titles, colours, categories, tags, pin status, and favourite statuses are securely persisted in SQLite.
7. **Dual Platform Deployment**: Fully prepared for static hosting on **Netlify** and Python backend hosting on **Render** with persistent disk storage.

---

## Database Schema

Extended SQLite schema with automated safe migrations:

```sql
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
);
```

---

## Installation & Running Locally

1. **Clone & Setup**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
2. **Run Flask Backend**:
   ```bash
   python app.py
   ```
3. **Open in Browser**:
   ```
   http://localhost:3000
   ```
