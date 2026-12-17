import sqlite3
from pathlib import Path
DB_PATH = Path(__file__).with_name('devtrack.db')
def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn
def init_db():
    conn=get_db_connection()
    conn.executescript('''
    CREATE TABLE IF NOT EXISTS admin_users(id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT UNIQUE NOT NULL, created_at TEXT DEFAULT CURRENT_TIMESTAMP);
    CREATE TABLE IF NOT EXISTS languages(id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT UNIQUE NOT NULL, category TEXT DEFAULT 'Programming Language');
    CREATE TABLE IF NOT EXISTS topic_progress(user_id INTEGER NOT NULL, language_id INTEGER NOT NULL, topic TEXT NOT NULL, completed INTEGER DEFAULT 0, PRIMARY KEY(user_id,language_id,topic));
    CREATE TABLE IF NOT EXISTS coding_sessions(id INTEGER PRIMARY KEY AUTOINCREMENT,user_id INTEGER NOT NULL,language_id INTEGER NOT NULL,elapsed_seconds INTEGER DEFAULT 0,created_at TEXT DEFAULT CURRENT_TIMESTAMP,updated_at TEXT DEFAULT CURRENT_TIMESTAMP);
    CREATE TABLE IF NOT EXISTS saved_codes(id INTEGER PRIMARY KEY AUTOINCREMENT,user_id INTEGER NOT NULL,language_id INTEGER NOT NULL,topic TEXT DEFAULT '',title TEXT NOT NULL,code TEXT NOT NULL,created_at TEXT DEFAULT CURRENT_TIMESTAMP);
    CREATE TABLE IF NOT EXISTS flow_diagrams(id INTEGER PRIMARY KEY AUTOINCREMENT,user_id INTEGER NOT NULL,title TEXT NOT NULL,diagram_data TEXT NOT NULL,updated_at TEXT DEFAULT CURRENT_TIMESTAMP,UNIQUE(user_id,title));
    ''')
    for lang in ['C','C++','Java','Python','JavaScript','DSA']:
        conn.execute('INSERT OR IGNORE INTO languages(name) VALUES(?)',(lang,))
    conn.commit(); conn.close()
