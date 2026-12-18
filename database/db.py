from typing import Any, Optional
import aiosqlite


class Database:
    """Асинхронний шар доступу до бази даних SQLite (CRUD для users та requests)."""

    def __init__(self, db_path: str) -> None:
        self.db_path = db_path

    async def init(self) -> None:
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute("PRAGMA foreign_keys = ON;")
            await db.execute(
                """
                CREATE TABLE IF NOT EXISTS users (
                    telegram_id INTEGER PRIMARY KEY,
                    username TEXT,
                    full_name TEXT NOT NULL,
                    lang TEXT NOT NULL DEFAULT 'uk',
                    created_at TEXT NOT NULL DEFAULT (datetime('now', 'localtime'))
                );
                """
            )
            await db.execute(
                """
                CREATE TABLE IF NOT EXISTS requests (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    title TEXT NOT NULL,
                    service_code TEXT NOT NULL,
                    description TEXT NOT NULL,
                    budget_usd REAL NOT NULL,
                    status TEXT NOT NULL DEFAULT 'new',
                    created_at TEXT NOT NULL DEFAULT (datetime('now', 'localtime')),
                    FOREIGN KEY (user_id) REFERENCES users(telegram_id) ON DELETE CASCADE
                );
                """
            )
            await db.execute(
                "CREATE INDEX IF NOT EXISTS idx_requests_user ON requests(user_id);"
            )
            await db.execute(
                "CREATE INDEX IF NOT EXISTS idx_requests_status ON requests(status);"
            )
            await db.commit()

    # --- USERS ---
    async def upsert_user(
        self, telegram_id: int, username: Optional[str], full_name: str
    ) -> None:
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(
                """
                INSERT INTO users (telegram_id, username, full_name)
                VALUES (?, ?, ?)
                ON CONFLICT(telegram_id) DO UPDATE SET
                    username = excluded.username,
                    full_name = excluded.full_name;
                """,
                (telegram_id, username, full_name),
            )
            await db.commit()

    async def get_user_lang(self, telegram_id: int) -> str:
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute(
                "SELECT lang FROM users WHERE telegram_id = ?;", (telegram_id,)
            )
            row = await cursor.fetchone()
            return row[0] if row else "uk"

    async def toggle_user_lang(self, telegram_id: int) -> str:
        current = await self.get_user_lang(telegram_id)
        new_lang = "en" if current == "uk" else "uk"
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(
                "UPDATE users SET lang = ? WHERE telegram_id = ?;",
                (new_lang, telegram_id),
            )
            await db.commit()
        return new_lang

    async def count_users(self) -> int:
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute("SELECT COUNT(*) FROM users;")
            row = await cursor.fetchone()
            return int(row[0]) if row else 0

    # --- REQUESTS (CRUD) ---
    async def create_request(
        self,
        user_id: int,
        title: str,
        service_code: str,
        description: str,
        budget_usd: float,
    ) -> int:
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute(
                """
                INSERT INTO requests (user_id, title, service_code, description, budget_usd)
                VALUES (?, ?, ?, ?, ?);
                """,
                (user_id, title, service_code, description, budget_usd),
            )
            await db.commit()
            return int(cursor.lastrowid)

    async def get_user_requests(self, user_id: int) -> list[dict[str, Any]]:
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            cursor = await db.execute(
                """
                SELECT * FROM requests
                WHERE user_id = ?
                ORDER BY id DESC;
                """,
                (user_id,),
            )
            rows = await cursor.fetchall()
            return [dict(r) for r in rows]

    async def get_all_requests(self) -> list[dict[str, Any]]:
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            cursor = await db.execute(
                """
                SELECT r.*, u.full_name, u.username
                FROM requests r
                LEFT JOIN users u ON r.user_id = u.telegram_id
                ORDER BY r.id DESC;
                """
            )
            rows = await cursor.fetchall()
            return [dict(r) for r in rows]

    async def get_request_by_id(self, req_id: int) -> Optional[dict[str, Any]]:
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            cursor = await db.execute(
                """
                SELECT r.*, u.full_name, u.username
                FROM requests r
                LEFT JOIN users u ON r.user_id = u.telegram_id
                WHERE r.id = ?;
                """,
                (req_id,),
            )
            row = await cursor.fetchone()
            return dict(row) if row else None

    async def update_request_description(
        self, req_id: int, user_id: int, new_description: str
    ) -> bool:
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute(
                """
                UPDATE requests
                SET description = ?
                WHERE id = ? AND user_id = ?;
                """,
                (new_description, req_id, user_id),
            )
            await db.commit()
            return cursor.rowcount > 0

    async def update_request_budget(
        self, req_id: int, user_id: int, new_budget: float
    ) -> bool:
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute(
                """
                UPDATE requests
                SET budget_usd = ?
                WHERE id = ? AND user_id = ?;
                """,
                (new_budget, req_id, user_id),
            )
            await db.commit()
            return cursor.rowcount > 0

    async def update_request_status(self, req_id: int, new_status: str) -> bool:
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute(
                "UPDATE requests SET status = ? WHERE id = ?;",
                (new_status, req_id),
            )
            await db.commit()
            return cursor.rowcount > 0

    async def delete_request(self, req_id: int, user_id: int) -> bool:
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute(
                "DELETE FROM requests WHERE id = ? AND user_id = ?;",
                (req_id, user_id),
            )
            await db.commit()
            return cursor.rowcount > 0

    async def count_requests(self) -> int:
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute("SELECT COUNT(*) FROM requests;")
            row = await cursor.fetchone()
            return int(row[0]) if row else 0
