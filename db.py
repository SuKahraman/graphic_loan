import sqlite3

def get_borclar(db_path):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("SELECT birim, tutar FROM borclar")
    borclar = cursor.fetchall()

    conn.close()
    return borclar