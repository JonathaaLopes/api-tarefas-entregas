# API de Tarefas e Entregas

API REST para gerenciamento de tarefas e entregas com **FastAPI**, **SQLite** e painel em **HTML**.

## Estrutura do Projeto

- `api.py` — API principal em FastAPI com rotas agrupadas em Painel, Tarefas e Entregas.
- `index.html` — Interface do painel.
- `init_entregas.py` — Inicialização da estrutura/dados de entregas.
- `passo2_banco.py` — Configuração do banco SQLite.
- `requirements.txt` — Dependências Python do projeto.
- `.env.example` — Exemplo de variáveis de ambiente.
- `.gitignore` — Arquivos ignorados no controle de versão.

## Como rodar localmente

```powershell
git clone [https://github.com/JonathaaLopes/api-tarefas-entregas.git](https://github.com/JonathaaLopes/api-tarefas-entregas.git)
cd api-tarefas-entregas
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
python passo2_banco.py
python init_entregas.py
uvicorn api:app --reload
