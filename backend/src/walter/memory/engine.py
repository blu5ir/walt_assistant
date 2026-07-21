"""
Walter AI — Memory System
SQLite for conversation history (Long-term)
ChromaDB for semantic fact store/preferences (Vector Memory)
"""

import sqlite3
import chromadb
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Any

class MemorySystem:
    def __init__(self, db_path: str = "memory/walter.db", chroma_path: str = "memory/chroma_db"):
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)

        # SQLite
        self.conn = sqlite3.connect(self.db_path, check_same_thread=False)
        self._init_sql()

        # ChromaDB
        self.chroma_client = chromadb.PersistentClient(path=str(chroma_path))
        self.collection = self.chroma_client.get_or_create_collection(name="walter_facts")

    def _init_sql(self):
        cursor = self.conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS history (
                id INTEGER PRIMARY KEY,
                role TEXT,
                content TEXT,
                timestamp DATETIME
            )
        """)
        self.conn.commit()

    def add_message(self, role: str, content: str):
        cursor = self.conn.cursor()
        cursor.execute("INSERT INTO history (role, content, timestamp) VALUES (?, ?, ?)",
                       (role, content, datetime.now()))
        self.conn.commit()

    def store_fact(self, fact: str, metadata: Dict[str, Any] = None):
        """Vector memory for user preferences and learned facts."""
        self.collection.add(
            documents=[fact],
            metadatas=[metadata or {}],
            ids=[str(datetime.now().timestamp())]
        )

    def retrieve_facts(self, query: str, n_results: int = 3) -> List[str]:
        results = self.collection.query(
            query_texts=[query],
            n_results=n_results
        )
        return results["documents"][0] if results["documents"] else []
