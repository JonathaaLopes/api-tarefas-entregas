import os
import sqlite3
from typing import Optional

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse
from pydantic import BaseModel

load_dotenv()
DB_PATH = os.getenv("DB_PATH", "estudos.db")

app = FastAPI(
    title="API de Tarefas e Entregas",
    description="API REST para gerenciamento de tarefas e entregas com persistência em SQLite.",
    version="1.0.0",
)


class TarefaCreate(BaseModel):
    titulo: str
    concluida: int = 0


class TarefaUpdate(BaseModel):
    titulo: Optional[str] = None
    concluida: Optional[int] = None


class EntregaCreate(BaseModel):
    disciplina: str
    titulo: str
    prazo: Optional[str] = None
    status: str = "Pendente"


class EntregaUpdate(BaseModel):
    disciplina: Optional[str] = None
    titulo: Optional[str] = None
    prazo: Optional[str] = None
    status: Optional[str] = None


def get_conexao():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


@app.get("/", tags=["Painel"])
def painel():
    return FileResponse("index.html")


@app.get("/tarefas", tags=["Tarefas"])
def listar_tarefas():
    conn = get_conexao()
    linhas = conn.execute(
        "SELECT id, titulo, concluida FROM tarefas ORDER BY id DESC"
    ).fetchall()
    conn.close()
    return [dict(linha) for linha in linhas]


@app.post("/tarefas", status_code=201, tags=["Tarefas"])
def criar_tarefa(tarefa: TarefaCreate):
    conn = get_conexao()
    cursor = conn.execute(
        "INSERT INTO tarefas (titulo, concluida) VALUES (?, ?)",
        (tarefa.titulo, tarefa.concluida),
    )
    conn.commit()
    novo_id = cursor.lastrowid
    conn.close()
    return {"id": novo_id, "titulo": tarefa.titulo, "concluida": tarefa.concluida}


@app.patch("/tarefas/{tarefa_id}", tags=["Tarefas"])
def atualizar_tarefa(tarefa_id: int, dados: TarefaUpdate):
    conn = get_conexao()
    atual = conn.execute(
        "SELECT id, titulo, concluida FROM tarefas WHERE id = ?",
        (tarefa_id,),
    ).fetchone()
    if atual is None:
        conn.close()
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")

    novo_titulo = dados.titulo if dados.titulo is not None else atual["titulo"]
    nova_concluida = dados.concluida if dados.concluida is not None else atual["concluida"]

    conn.execute(
        "UPDATE tarefas SET titulo = ?, concluida = ? WHERE id = ?",
        (novo_titulo, nova_concluida, tarefa_id),
    )
    conn.commit()
    conn.close()
    return {"id": tarefa_id, "titulo": novo_titulo, "concluida": nova_concluida}


@app.delete("/tarefas/{tarefa_id}", tags=["Tarefas"])
def remover_tarefa(tarefa_id: int):
    conn = get_conexao()
    cursor = conn.execute("DELETE FROM tarefas WHERE id = ?", (tarefa_id,))
    conn.commit()
    conn.close()
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return {"removida_id": tarefa_id}


@app.get("/entregas", tags=["Entregas"])
def listar_entregas(
    disciplina: Optional[str] = Query(default=None),
    status: Optional[str] = Query(default=None),
):
    conn = get_conexao()
    sql = "SELECT id, disciplina, titulo, prazo, status FROM entregas WHERE 1=1"
    params = []

    if disciplina:
        sql += " AND disciplina = ?"
        params.append(disciplina)
    if status:
        sql += " AND status = ?"
        params.append(status)

    sql += " ORDER BY prazo IS NULL, prazo ASC, id DESC"
    linhas = conn.execute(sql, params).fetchall()
    conn.close()
    return [dict(linha) for linha in linhas]


@app.post("/entregas", status_code=201, tags=["Entregas"])
def criar_entrega(entrega: EntregaCreate):
    conn = get_conexao()
    cursor = conn.execute(
        "INSERT INTO entregas (disciplina, titulo, prazo, status) VALUES (?, ?, ?, ?)",
        (entrega.disciplina, entrega.titulo, entrega.prazo, entrega.status),
    )
    conn.commit()
    novo_id = cursor.lastrowid
    conn.close()
    return {"id": novo_id, **entrega.model_dump()}


@app.patch("/entregas/{entrega_id}", tags=["Entregas"])
def atualizar_entrega(entrega_id: int, dados: EntregaUpdate):
    conn = get_conexao()
    atual = conn.execute(
        "SELECT id, disciplina, titulo, prazo, status FROM entregas WHERE id = ?",
        (entrega_id,),
    ).fetchone()
    if atual is None:
        conn.close()
        raise HTTPException(status_code=404, detail="Entrega não encontrada")

    nova_disciplina = dados.disciplina if dados.disciplina is not None else atual["disciplina"]
    novo_titulo = dados.titulo if dados.titulo is not None else atual["titulo"]
    novo_prazo = dados.prazo if dados.prazo is not None else atual["prazo"]
    novo_status = dados.status if dados.status is not None else atual["status"]

    conn.execute(
        """
        UPDATE entregas
        SET disciplina = ?, titulo = ?, prazo = ?, status = ?
        WHERE id = ?
        """,
        (nova_disciplina, novo_titulo, novo_prazo, novo_status, entrega_id),
    )
    conn.commit()
    conn.close()
    return {
        "id": entrega_id,
        "disciplina": nova_disciplina,
        "titulo": novo_titulo,
        "prazo": novo_prazo,
        "status": novo_status,
    }


@app.delete("/entregas/{entrega_id}", tags=["Entregas"])
def remover_entrega(entrega_id: int):
    conn = get_conexao()
    cursor = conn.execute("DELETE FROM entregas WHERE id = ?", (entrega_id,))
    conn.commit()
    conn.close()
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Entrega não encontrada")
    return {"removida_id": entrega_id}
