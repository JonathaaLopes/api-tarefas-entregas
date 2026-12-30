import sqlite3

conexao = sqlite3.connect("estudos.db")
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS tarefas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL,
    concluida INTEGER NOT NULL DEFAULT 0
)
""")

cursor.execute(
    "INSERT INTO tarefas (titulo, concluida) VALUES (?, ?)",
    ("Testar escrita no Letos", 0),
)

conexao.commit()

linhas = cursor.execute(
    "SELECT id, titulo, concluida FROM tarefas WHERE concluida = ? ORDER BY id DESC",
    (1,),
).fetchall()

for linha in linhas:
    print(linha)

conexao.close()
