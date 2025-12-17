import sqlite3
import json
from datetime import datetime

DB_NAME = "focus_dna.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

# -------------------------
# SAVE RESULT
# -------------------------
def save_result(dna, scores):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            dna TEXT,
            scores TEXT,
            created_at TEXT
        )
    """)

    cur.execute("""
        INSERT INTO results (dna, scores, created_at)
        VALUES (?, ?, ?)
    """, (dna, json.dumps(scores), datetime.now().isoformat()))

    conn.commit()
    conn.close()

# -------------------------
# LOG DISTRACTION
# -------------------------
def log_distraction(dna, distraction):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS distractions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            dna TEXT,
            distraction TEXT,
            created_at TEXT
        )
    """)

    cur.execute("""
        INSERT INTO distractions (dna, distraction, created_at)
        VALUES (?, ?, ?)
    """, (dna, distraction, datetime.now().isoformat()))

    conn.commit()
    conn.close()

# -------------------------
# DASHBOARD DATA
# -------------------------
def get_dashboard_data():
    conn = get_connection()
    cur = conn.cursor()

    # Top overall
    cur.execute("""
        SELECT distraction, COUNT(*) as count
        FROM distractions
        GROUP BY distraction
        ORDER BY count DESC
    """)
    top_overall = [
        {"distraction": row[0], "count": row[1]}
        for row in cur.fetchall()
    ]

    # By DNA
    cur.execute("""
        SELECT dna, distraction, COUNT(*) as count
        FROM distractions
        GROUP BY dna, distraction
        ORDER BY count DESC
    """)
    by_dna = [
        {"dna": row[0], "distraction": row[1], "count": row[2]}
        for row in cur.fetchall()
    ]

    # Recent logs
    cur.execute("""
        SELECT created_at, dna, distraction
        FROM distractions
        ORDER BY created_at DESC
        LIMIT 10
    """)
    recent = [
        {"timestamp": row[0], "dna": row[1], "distraction": row[2]}
        for row in cur.fetchall()
    ]

    conn.close()
    return top_overall, by_dna, recent