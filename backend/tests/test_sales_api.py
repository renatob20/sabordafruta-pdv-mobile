import sqlite3

import pytest
from fastapi.testclient import TestClient

from app.main import create_app


@pytest.fixture
def db_path(tmp_path):
    return str(tmp_path / "teste.db")


@pytest.fixture
def client(db_path):
    return TestClient(create_app(db_path))


def venda_base(uuid="venda-0001-aaaa", **extra):
    corpo = {
        "uuid": uuid,
        "operador": "ana",
        "itens": [
            {"nome": "Sorvete / Açaí", "tipo": "Sorvete", "origem": "balanca_ocr",
             "peso_g": 450, "subtotal_centavos": 2475},
            {"nome": "Picolé de Morango", "tipo": "Picolé", "origem": "manual",
             "quantidade": 2, "preco_unit_centavos": 400, "subtotal_centavos": 800},
        ],
        # total = 3275
        "pagamentos": [
            {"pagante": 1, "forma": "pix", "valor_centavos": 2000},
            {"pagante": 2, "forma": "dinheiro", "valor_centavos": 1275, "recebido_centavos": 2000},
        ],
    }
    corpo.update(extra)
    return corpo


def test_saude(client):
    assert client.get("/saude").json()["status"] == "ok"


def test_venda_dividida_com_troco(client):
    r = client.post("/vendas", json=venda_base())
    assert r.status_code == 201, r.text
    dados = r.json()
    assert dados["total_centavos"] == 3275
    assert dados["troco_centavos"] == 725  # 20,00 recebido - 12,75 devido
    assert [p["forma"] for p in dados["pagamentos"]] == ["pix", "dinheiro"]


def test_valor_da_balanca_nao_e_recalculado(client):
    # Item da balança com peso e valor "incoerentes" entre si: o valor do visor vale.
    corpo = venda_base()
    corpo["itens"] = [{"nome": "Sorvete / Açaí", "origem": "balanca_ocr",
                       "peso_g": 1, "preco_unit_centavos": 99999, "quantidade": 1,
                       "subtotal_centavos": 2475}]
    corpo["pagamentos"] = [{"forma": "pix", "valor_centavos": 2475}]
    assert client.post("/vendas", json=corpo).status_code == 201


def test_envio_repetido_nao_duplica(client, db_path):
    corpo = venda_base()
    assert client.post("/vendas", json=corpo).status_code == 201
    r2 = client.post("/vendas", json=corpo)
    assert r2.status_code == 200
    assert r2.json()["duplicada"] is True
    n = sqlite3.connect(db_path).execute("SELECT COUNT(*) FROM vendas").fetchone()[0]
    assert n == 1


def test_pagamentos_que_nao_fecham_o_total(client):
    corpo = venda_base()
    corpo["pagamentos"][0]["valor_centavos"] = 1000  # faltam R$ 10,00
    r = client.post("/vendas", json=corpo)
    assert r.status_code == 422
    assert "não fecham" in r.json()["detail"]


def test_dinheiro_recebido_menor_que_devido(client):
    corpo = venda_base()
    corpo["pagamentos"][1]["recebido_centavos"] = 1000
    assert client.post("/vendas", json=corpo).status_code == 422


def test_subtotal_de_item_manual_precisa_bater(client):
    corpo = venda_base()
    corpo["itens"][1]["subtotal_centavos"] = 700  # 2 x 4,00 = 8,00
    assert client.post("/vendas", json=corpo).status_code == 422


def test_consulta_por_uuid(client):
    client.post("/vendas", json=venda_base())
    assert client.get("/vendas/venda-0001-aaaa").status_code == 200
    assert client.get("/vendas/nao-existe-123").status_code == 404


def test_grava_no_formato_do_desktop_atual(client, db_path):
    client.post("/vendas", json=venda_base())
    con = sqlite3.connect(db_path)
    total, forma, troco = con.execute(
        "SELECT total, forma_pagamento, troco FROM vendas"
    ).fetchone()
    assert total == 32.75           # REAL em reais: relatórios antigos continuam lendo
    assert forma == "dinheiro + pix"
    assert troco == 7.25
    peso_kg, subtotal = con.execute(
        "SELECT peso_kg, subtotal FROM venda_items WHERE origem = 'balanca_ocr'"
    ).fetchone()
    assert peso_kg == 0.45 and subtotal == 24.75


def test_migra_banco_antigo_sem_perder_dados(db_path):
    con = sqlite3.connect(db_path)
    con.executescript("""
        CREATE TABLE vendas (id INTEGER PRIMARY KEY AUTOINCREMENT, tipo_produto TEXT,
            data_venda TEXT NOT NULL, operador TEXT, forma_pagamento TEXT,
            valor_recebido REAL, troco REAL, total REAL DEFAULT 0.0);
        INSERT INTO vendas (tipo_produto, data_venda, operador, forma_pagamento, total)
            VALUES ('Picolé', '2026-01-01 10:00:00', 'admin', 'Dinheiro', 4.0);
    """)
    con.commit()
    con.close()
    app_client = TestClient(create_app(db_path))
    assert app_client.post("/vendas", json=venda_base()).status_code == 201
    con = sqlite3.connect(db_path)
    assert con.execute("SELECT COUNT(*) FROM vendas").fetchone()[0] == 2
    assert con.execute("SELECT total FROM vendas WHERE id = 1").fetchone()[0] == 4.0


def test_lista_produtos(client, db_path):
    con = sqlite3.connect(db_path)
    con.execute("INSERT INTO produtos (nome, tipo, preco) VALUES ('Picolé de Uva', 'Picolé', 4.5)")
    con.commit()
    r = client.get("/produtos").json()
    assert r[0]["preco_centavos"] == 450
