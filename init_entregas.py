import sqlite3

conn = sqlite3.connect("estudos.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS entregas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    disciplina TEXT NOT NULL,
    titulo TEXT NOT NULL,
    prazo TEXT,
    status TEXT NOT NULL DEFAULT 'Pendente'
)
""")

conn.commit()
conn.close()
print("Tabela 'entregas' criada com sucesso.")
