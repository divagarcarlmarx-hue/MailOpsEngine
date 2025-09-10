import os
import sqlite3
from typing import List
from service.domain.entity.email import EmailEntity
from service.domain.repository.email_repository import EmailRepository
from datetime import datetime, date

from service.service.common.path_utils import BASE_DIR


class SQLiteEmailRepository(EmailRepository):
    """SQLite implementation"""

    def __init__(self):

        datastore_path = os.path.join(BASE_DIR, "emails.db")

        self.db_path = datastore_path
        self._init_db()

    def _init_db(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS emails (
            id TEXT PRIMARY KEY,
            sender TEXT,
            "to" TEXT,
            cc TEXT,
            subject TEXT,
            sent_date TEXT,
            received_date TEXT,
            snippet TEXT,
            collected_date TEXT,
            processed INTEGER DEFAULT 0
        )
        """)
        conn.commit()
        conn.close()

    def save_emails(self, emails: List[EmailEntity]):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        for email in emails:
            cursor.execute("""
            INSERT OR REPLACE INTO emails (id, sender, "to", cc, subject, sent_date, received_date, snippet, collected_date)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                email.id,
                email.sender,
                email.to,
                email.cc,
                email.subject,
                email.sent_date.isoformat(),
                email.received_date.isoformat(),
                email.snippet,
                email.collected_date.isoformat()
            ))
        conn.commit()
        conn.close()

    def get_all_emails(self) -> List[EmailEntity]:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("""
            SELECT id, sender, "to", cc, subject, sent_date, received_date, snippet, collected_date 
            FROM emails
        """)
        rows = cursor.fetchall()
        conn.close()

        return [
            EmailEntity(
                id=row[0],
                sender=row[1],
                to=row[2],
                cc=row[3],
                subject=row[4],
                sent_date=datetime.fromisoformat(row[5]),
                received_date=datetime.fromisoformat(row[6]),
                snippet=row[7],
                collected_date=datetime.fromisoformat(row[8])
            )
            for row in rows
        ]

    def get_emails_collected_today(self) -> List[EmailEntity]:
        """Fetch only emails collected today (based on collected_date)."""
        today = date.today().isoformat()  # YYYY-MM-DD
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("""
            SELECT id, sender, "to", cc, subject, sent_date, received_date, snippet, collected_date
            FROM emails
            WHERE date(collected_date) = ? AND processed = 0
        """, (today,))
        rows = cursor.fetchall()
        conn.close()

        return [
            EmailEntity(
                id=row[0],
                sender=row[1],
                to=row[2],
                cc=row[3],
                subject=row[4],
                sent_date=datetime.fromisoformat(row[5]),
                received_date=datetime.fromisoformat(row[6]),
                snippet=row[7],
                collected_date=datetime.fromisoformat(row[8])
            )
            for row in rows
        ]

    def mark_as_processed(self, ids: List[str]):
        """Mark given email IDs as processed."""
        if not ids:
            return
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.executemany(
            "UPDATE emails SET processed = 1 WHERE id = ?",
            [(id_,) for id_ in ids]
        )
        conn.commit()
        conn.close()