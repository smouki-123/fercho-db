# database.py
import sqlite3

# Conexión a la base de datos (se crea si no existe)
con = sqlite3.connect('market.db')
cur = con.cursor()

# Crear tabla si no existe
cur.execute('''
    CREATE TABLE IF NOT EXISTS users (
        firstname TEXT,
        lastname TEXT,
        id_number TEXT,
        email TEXT
    )
''')
con.commit()
