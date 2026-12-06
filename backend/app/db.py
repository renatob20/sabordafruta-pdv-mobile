"""SQLite compatível com o banco do sistema desktop atual (acaiteria.db).

As tabelas legadas (vendas, venda_items, produtos) continuam com as mesmas colunas.
Só ACRESCENTAMOS colunas e a tabela venda_pagamentos; nada é apagado.
"""
import os
import sqlite3
from pathlib import Path

DEFAULT_DB = os.environ.get("SABOR_DB_PATH", "data/sabordafruta.db")

SCHEMA = """
CREATE TABLE IF NOT EXISTS produtos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT,
    tipo TEXT NOT NULL,
    sabor TEXT,
    preco REAL NOT NULL,
    estoque INTEGER DEFAULT 0
);
CREATE TABLE IF NOT EXISTS vendas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tipo_produto TEXT,
    data_venda TEXT NOT NULL,
    operador TEXT,
    forma_pagamento TEXT,
    valor_recebido REAL DEFAULT 0.0,
    troco REAL DEFAULT 0.0,
    total REAL DEFAULT 0.0
);
CREATE TABLE IF NOT EXISTS venda_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    venda_id INTEGER NOT NULL,
    produto_id INTEGER,
    produto_nome TEXT,
    tipo TEXT,
    quantidade INTEGER,
    peso_kg REAL,
    preco_unitario REAL,
    subtotal REAL,
    FOREIGN KEY(venda_id) REFERENCES vendas(id)
);
CREATE TABLE IF NOT EXISTS venda_pagamentos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    venda_id INTEGER NOT NULL REFERENCES vendas(id),
    pagante INTEGER NOT NULL DEFAULT 1,
    forma TEXT NOT NULL,
    valor_centavos INTEGER NOT NULL,
    recebido_centavos INTEGER,
    troco_centavos INTEGER NOT NULL DEFAULT 0
);
"""

# Colunas novas, adicionadas só se faltarem (bancos antigos).
NEW_COLUMNS = {
    "vendas": {
        "uuid": "TEXT",
        "origem": "TEXT DEFAULT 'desktop'",
        "device_id": "TEXT",
        "status": "TEXT DEFAULT 'concluida'",
        "criada_no_dispositivo_em": "TEXT",
        "total_centavos": "INTEGER",
        "troco_centavos": "INTEGER",
    },
    "venda_items": {
        "origem": "TEXT DEFAULT 'manual'",
        "peso_g": "INTEGER",
        "preco_unit_centavos": "INTEGER",
        "subtotal_centavos": "INTEGER",
    },
}


def connect(db_path: str = DEFAULT_DB) -> sqlite3.Connection:
    if db_path != ":memory:":
        Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    # check_same_thread=False: o FastAPI pode abrir e usar a conexão em threads diferentes.
    conn = sqlite3.connect(db_path, timeout=10.0, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("PRAGMA journal_mode = WAL")
    conn.execute("PRAGMA busy_timeout = 10000")
    return conn


def ensure_schema(conn: sqlite3.Connection) -> None:
    conn.executescript(SCHEMA)
    for tabela, colunas in NEW_COLUMNS.items():
        existentes = {r["name"] for r in conn.execute(f"PRAGMA table_info({tabela})")}
        for nome, tipo in colunas.items():
            if nome not in existentes:
                conn.execute(f"ALTER TABLE {tabela} ADD COLUMN {nome} {tipo}")
    # Vendas antigas ficam com uuid NULL (vários NULL são permitidos no índice único).
    conn.execute("CREATE UNIQUE INDEX IF NOT EXISTS ux_vendas_uuid ON vendas(uuid)")
    conn.commit()
