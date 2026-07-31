import aiosqlite
from datetime import datetime

DB_PATH = "advertisements.db"

async def init_db():
    """Создаёт таблицу, если её нет"""
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute('''
            CREATE TABLE IF NOT EXISTS advertisements (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT NOT NULL,
                created_at TEXT NOT NULL,
                owner TEXT NOT NULL
            )
        ''')
        await db.commit()

async def get_all_ads():
    """Возвращает все объявления"""
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute('SELECT * FROM advertisements')
        rows = await cursor.fetchall()
        return [dict(row) for row in rows]

async def get_ad(ad_id: int):
    """Возвращает одно объявление по id"""
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute('SELECT * FROM advertisements WHERE id = ?', (ad_id,))
        row = await cursor.fetchone()
        return dict(row) if row else None

async def create_ad(title: str, description: str, owner: str):
    """Создаёт объявление"""
    created_at = datetime.utcnow().isoformat()
    async with aiosqlite.connect(DB_PATH) as db:
        cursor = await db.execute(
            'INSERT INTO advertisements (title, description, created_at, owner) VALUES (?, ?, ?, ?)',
            (title, description, created_at, owner)
        )
        await db.commit()
        ad_id = cursor.lastrowid
    return await get_ad(ad_id)

async def update_ad(ad_id: int, title: str, description: str, owner: str):
    """Обновляет объявление"""
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            'UPDATE advertisements SET title = ?, description = ?, owner = ? WHERE id = ?',
            (title, description, owner, ad_id)
        )
        await db.commit()
    return await get_ad(ad_id)

async def delete_ad(ad_id: int):
    """Удаляет объявление"""
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute('DELETE FROM advertisements WHERE id = ?', (ad_id,))
        await db.commit()