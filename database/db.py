import sqlite3
import os
from datetime import datetime, timedelta
from pathlib import Path

# Путь к базе данных
DB_PATH = Path(__file__).parent.parent / "database" / "halalify.db"


def get_connection():
    """Создаёт и возвращает соединение с БД"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Создаёт таблицы если их нет"""
    conn = get_connection()
    cursor = conn.cursor()
    
    # Таблица пользователей
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            telegram_id INTEGER UNIQUE,
            created_at TEXT
        )
    """)
    
    # Таблица транзакций
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            type TEXT,
            amount REAL,
            category TEXT,
            note TEXT,
            halal_status TEXT,
            created_at TEXT,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)
    
    conn.commit()
    conn.close()


def get_or_create_user(telegram_id: int) -> int:
    """Получает или создаёт пользователя, возвращает user_id"""
    conn = get_connection()
    cursor = conn.cursor()
    
    # Проверяем существование пользователя
    cursor.execute("SELECT id FROM users WHERE telegram_id = ?", (telegram_id,))
    row = cursor.fetchone()
    
    if row:
        user_id = row["id"]
    else:
        # Создаём нового пользователя
        created_at = datetime.now().isoformat()
        cursor.execute(
            "INSERT INTO users (telegram_id, created_at) VALUES (?, ?)",
            (telegram_id, created_at)
        )
        user_id = cursor.lastrowid
    
    conn.commit()
    conn.close()
    return user_id


def save_transaction(
    user_id: int,
    transaction_type: str,
    amount: float,
    category: str,
    note: str = None,
    halal_status: str = None
):
    """Сохраняет транзакцию в БД"""
    conn = get_connection()
    cursor = conn.cursor()
    
    created_at = datetime.now().isoformat()
    
    cursor.execute("""
        INSERT INTO transactions 
        (user_id, type, amount, category, note, halal_status, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (user_id, transaction_type, amount, category, note, halal_status, created_at))
    
    conn.commit()
    conn.close()


def get_report_data(user_id: int, days: int = 7):
    """
    Получает данные для отчёта за последние N дней
    Возвращает словарь с метриками
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    # Вычисляем дату начала периода
    start_date = (datetime.now() - timedelta(days=days)).isoformat()
    
    # Общая сумма доходов
    cursor.execute("""
        SELECT COALESCE(SUM(amount), 0) as total
        FROM transactions
        WHERE user_id = ? AND type = 'income' AND created_at >= ?
    """, (user_id, start_date))
    total_income = cursor.fetchone()["total"] or 0
    
    # Общая сумма расходов
    cursor.execute("""
        SELECT COALESCE(SUM(amount), 0) as total
        FROM transactions
        WHERE user_id = ? AND type = 'expense' AND created_at >= ?
    """, (user_id, start_date))
    total_expense = cursor.fetchone()["total"] or 0
    
    # Топ-3 категории расходов
    cursor.execute("""
        SELECT category, SUM(amount) as total
        FROM transactions
        WHERE user_id = ? AND type = 'expense' AND created_at >= ?
        GROUP BY category
        ORDER BY total DESC
        LIMIT 3
    """, (user_id, start_date))
    top_categories = cursor.fetchall()
    
    # Распределение расходов по halal_status
    cursor.execute("""
        SELECT 
            COALESCE(halal_status, 'unknown') as status,
            SUM(amount) as total
        FROM transactions
        WHERE user_id = ? AND type = 'expense' AND created_at >= ?
        GROUP BY halal_status
    """, (user_id, start_date))
    status_distribution = cursor.fetchall()
    
    conn.close()
    
    return {
        "total_income": total_income,
        "total_expense": total_expense,
        "top_categories": top_categories,
        "status_distribution": status_distribution
    }
