import sqlite3
from pathlib import Path

class Database:
    def __init__(self, path=None):
        path = path or Path.home() / 'GreenTech Logistics' / 'greentech.db'
        if str(path) != ':memory:':
            Path(path).parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(path)
        self.conn.row_factory = sqlite3.Row
        self.conn.execute('''CREATE TABLE IF NOT EXISTS orders (
            seq INTEGER PRIMARY KEY AUTOINCREMENT, order_id TEXT NOT NULL UNIQUE,
            name TEXT NOT NULL, kind TEXT NOT NULL CHECK(kind IN ('U','S')),
            status TEXT NOT NULL DEFAULT 'Pending', route TEXT,
            ready_at INTEGER, created_at TEXT DEFAULT CURRENT_TIMESTAMP)''')
        self.conn.commit()

    def rows(self):
        return [dict(r) for r in self.conn.execute('SELECT * FROM orders ORDER BY seq')]

    def add(self, order_id, name, kind):
        with self.conn:
            self.conn.execute('INSERT INTO orders(order_id,name,kind) VALUES (?,?,?)', (order_id,name,kind))

    def update(self, order_id, status, route=None):
        with self.conn:
            if status == 'Ready':
                self.conn.execute('UPDATE orders SET status=?, ready_at=(SELECT COALESCE(MAX(ready_at),0)+1 FROM orders) WHERE order_id=?', (status,order_id))
            else:
                self.conn.execute('UPDATE orders SET status=?, route=? WHERE order_id=?', (status,route,order_id))

    def close(self):
        self.conn.close()
