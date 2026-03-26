import sqlite3
from datetime import datetime

DB_PATH = 'weather.db'


def init_db():
    """初始化数据库：创建查询历史记录表"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # 创建查询历史表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS query_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            city TEXT NOT NULL,
            temperature TEXT,
            weather_text TEXT,
            humidity TEXT,
            wind_dir TEXT,
            wind_scale TEXT,
            query_time TEXT NOT NULL
        )
    ''')

    conn.commit()
    conn.close()
    print("✅ 数据库初始化成功")


def save_query(city, weather_data):
    """保存查询记录到数据库"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    query_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    cursor.execute('''
        INSERT INTO query_history (city, temperature, weather_text, humidity, wind_dir, wind_scale, query_time)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', (
        city,
        weather_data.get('temp'),
        weather_data.get('text'),
        weather_data.get('humidity'),
        weather_data.get('windDir'),
        weather_data.get('windScale'),
        query_time
    ))

    conn.commit()
    conn.close()


def get_history(limit=10):
    """获取最近的历史查询记录"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute('''
        SELECT city, temperature, weather_text, humidity, wind_dir, wind_scale, query_time
        FROM query_history
        ORDER BY query_time DESC
        LIMIT ?
    ''', (limit,))

    rows = cursor.fetchall()
    conn.close()

    history = []
    for row in rows:
        history.append({
            'city': row[0],
            'temperature': row[1],
            'weather_text': row[2],
            'humidity': row[3],
            'wind_dir': row[4],
            'wind_scale': row[5],
            'query_time': row[6]
        })

    return history


def get_statistics():
    """获取统计信息"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # 总查询次数
    cursor.execute('SELECT COUNT(*) FROM query_history')
    total_queries = cursor.fetchone()[0]

    # 最常查询的城市
    cursor.execute('''
        SELECT city, COUNT(*) as count
        FROM query_history
        GROUP BY city
        ORDER BY count DESC
        LIMIT 1
    ''')
    most_searched = cursor.fetchone()

    conn.close()

    return {
        'total_queries': total_queries,
        'most_searched_city': most_searched[0] if most_searched else '暂无',
        'most_searched_count': most_searched[1] if most_searched else 0
    }