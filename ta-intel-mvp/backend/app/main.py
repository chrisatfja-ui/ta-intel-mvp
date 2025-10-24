from fastapi import FastAPI
import os, time, json
import sqlite3
from typing import List, Dict
import psycopg2
from psycopg2.extras import RealDictCursor

app = FastAPI(title='TA Intelligence API (Demo)')

DB_URL = os.environ.get('DATABASE_URL', 'sqlite:///./ta_demo.db')
USE_POSTGRES = DB_URL.startswith('postgres')

# Simple table initialization for either Postgres or SQLite
def init_db():
    if USE_POSTGRES:
        try:
            conn = psycopg2.connect(DB_URL, cursor_factory=RealDictCursor)
            cur = conn.cursor()
            cur.execute("""
            CREATE TABLE IF NOT EXISTS job_postings (
                id SERIAL PRIMARY KEY,
                source TEXT,
                source_id TEXT,
                title TEXT,
                job_text TEXT,
                fetched_at TIMESTAMP DEFAULT now()
            );
            """)
            conn.commit()
            cur.close()
            conn.close()
            print('Initialized Postgres DB')
            return True
        except Exception as e:
            print('Postgres init failed, falling back to sqlite:', e)
    # SQLite fallback
    con = sqlite3.connect('ta_demo.db')
    cur = con.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS job_postings (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        source TEXT,
        source_id TEXT,
        title TEXT,
        job_text TEXT,
        fetched_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """)
    con.commit()
    con.close()
    print('Initialized SQLite DB')
    return False

USE_POSTGRES = init_db()

@app.get('/v1/jobs')
def list_jobs(limit: int = 50):
    items = []
    if USE_POSTGRES:
        conn = psycopg2.connect(DB_URL, cursor_factory=RealDictCursor)
        cur = conn.cursor()
        cur.execute('SELECT id, source, source_id, title, job_text, fetched_at FROM job_postings ORDER BY fetched_at DESC LIMIT %s', (limit,))
        items = cur.fetchall()
        cur.close(); conn.close()
    else:
        con = sqlite3.connect('ta_demo.db')
        con.row_factory = sqlite3.Row
        cur = con.cursor()
        cur.execute('SELECT id, source, source_id, title, job_text, fetched_at FROM job_postings ORDER BY fetched_at DESC LIMIT ?', (limit,))
        rows = cur.fetchall()
        items = [dict(r) for r in rows]
        con.close()
    return {'items': items}

@app.get('/v1/signals')
def list_signals():
    # Demo signals are static for now
    signals = [
        {'id': 's1', 'signal_type': 'skill_spike', 'score': 85, 'payload': {'skill': 'Python', 'location': 'London'}},
        {'id': 's2', 'signal_type': 'company_hiring_surge', 'score': 72, 'payload': {'company': 'Acme Corp', 'count': 34}},
    ]
    return {'items': signals}

@app.get('/')
def root():
    return {'msg': 'TA Intelligence API running'}
