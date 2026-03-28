import sqlite3
import json

DB_NAME = "sentinel.db"

def initialize_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS alerts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT,
        source_ip TEXT,
        attack TEXT,
        confidence REAL,
        risk_score INTEGER,
        severity TEXT,
        action TEXT,
        mode TEXT,
        audit_trail TEXT
    )
    """)

    conn.commit()
    conn.close()


def insert_alert(alert):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute("""
    INSERT INTO alerts (
        timestamp, source_ip, attack,
        confidence, risk_score,
        severity, action, mode, audit_trail
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        alert["timestamp"],
        alert["source_ip"],
        alert["attack"],
        alert["confidence"],
        alert["risk_score"],
        alert["severity"],
        alert["action"],
        alert.get("mode", "REAL"),
        json.dumps(alert["audit_trail"])
    ))

    conn.commit()
    conn.close()


def fetch_recent_alerts(limit=200):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute("""
    SELECT timestamp, source_ip, attack,
           confidence, risk_score,
           severity, action, mode, audit_trail
    FROM alerts
    ORDER BY datetime(timestamp) DESC
    LIMIT ?
    """, (limit,))

    rows = c.fetchall()
    conn.close()

    alerts = []
    for r in rows:
        alerts.append({
            "timestamp": r[0],
            "source_ip": r[1],
            "attack": r[2],
            "confidence": r[3],
            "risk_score": r[4],
            "severity": r[5],
            "action": r[6],
            "mode": r[7],
            "audit_trail": json.loads(r[8])
        })

    return alerts