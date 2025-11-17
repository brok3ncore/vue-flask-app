import sqlite3
import os

def init_db():
    db_path = os.path.join(os.path.dirname(__file__), 'user_db')
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Создание таблийы
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name TEXT NOT NULL,    
            last_name TEXT NOT NULL,
            gender TEXT NOT NULL,
            age INTEGER NOT NULL,
            phone TEXT NOT NULL,
            email TEXT NOT NULL,
            address TEXT NOT NULL,
            salary REAL NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    if cursor.fetchone()[0] == 0:
        sample_users = [
            ('Иван', 'Иванов', 'Мужской', 30, '+7(999)123-45-67', 'ivan@example.com', 'ул. Ленина, 1', 50000.0),
            ('Мария', 'Петрова', 'Женский', 25, '+7(999)234-56-78', 'maria@example.com', 'ул. Пушкина, 2', 45000.0),
            ('Алексей', 'Сидоров', 'Мужской', 35, '+7(999)345-67-89', 'alexey@example.com', 'ул. Гагарина, 3', 60000.0),
            ('Елена', 'Козлова', 'Женский', 28, '+7(999)456-78-90', 'elena@example.com', 'ул. Кирова, 4', 52000.0),
            ('Дмитрий', 'Смирнов', 'Мужской', 42, '+7(999)567-89-01', 'dmitry@example.com', 'ул. Советская, 5', 70000.0),
            ('Анна', 'Морозова', 'Женский', 33, '+7(999)678-90-12', 'anna@example.com', 'ул. Молодежная, 6', 48000.0),
            ('Сергей', 'Волков', 'Мужской', 29, '+7(999)789-01-23', 'sergey@example.com', 'ул. Школьная, 7', 55000.0),
            ('Ольга', 'Белова', 'Женский', 31, '+7(999)890-12-34', 'olga@example.com', 'ул. Садовая, 8', 51000.0),
            ('Андрей', 'Михайлов', 'Мужской', 27, '+7(999)901-23-45', 'andrey@example.com', 'ул. Центральная, 9', 47000.0),
            ('Татьяна', 'Федорова', 'Женский', 36, '+7(999)012-34-56', 'tatyana@example.com', 'ул. Юбилейная, 10', 58000.0)
        ]

        cursor.executemany("""
            INSERT INTO user (first_name, last_name, gender, age, phone, email, address, salary)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, sample_users)
    conn.commit()
    conn.close()
    return db_path


def get_db_connection():
    db_path = os.path.join(os.path.dirname(__file__), 'user_db')
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn

