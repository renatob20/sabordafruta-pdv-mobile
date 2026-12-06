"""Regras de negócio da venda. Sem FastAPI aqui: o desktop pode usar o mesmo código."""
import sqlite3
from datetime import datetime

from .. import money
from ..schemas import (
    Forma,
    ItemIn,
    Origem,
    PagamentoIn,
    PagamentoOut,
    VendaIn,
    VendaOut,
)


class RegraDeNegocioErro(ValueError):
    """Venda inválida segundo as regras do caixa (vira HTTP 422)."""


def validar(venda: VendaIn) -> tuple[int, list[PagamentoOut]]:
    """Confere itens e pagamentos. Devolve (total, pagamentos com troco calculado)."""
    for item in venda.itens:
        # Sorvete lido da balança: o valor do visor vale, não se recalcula.
        if item.origem == Origem.balanca_ocr:
            continue
        if item.quantidade is not None and item.preco_unit_centavos is not None:
            esperado = item.quantidade * item.preco_unit_centavos
            if esperado != item.subtotal_centavos:
                raise RegraDeNegocioErro(
                    f"Subtotal de '{item.nome}' não bate: {item.subtotal_centavos} "
                    f"!= {item.quantidade} x {item.preco_unit_centavos}"
                )

    total = sum(i.subtotal_centavos for i in venda.itens)

    soma_pagamentos = sum(p.valor_centavos for p in venda.pagamentos)
    if soma_pagamentos != total:
        raise RegraDeNegocioErro(
            f"Pagamentos ({soma_pagamentos}) não fecham com o total ({total})"
        )

    saida: list[PagamentoOut] = []
    for p in venda.pagamentos:
        troco = 0
        recebido = None
        if p.forma == Forma.dinheiro:
            recebido = p.recebido_centavos or p.valor_centavos
            try:
                troco = money.troco(recebido, p.valor_centavos)
            except ValueError as e:
                raise RegraDeNegocioErro(str(e)) from e
        elif p.recebido_centavos is not None:
            raise RegraDeNegocioErro("recebido_centavos só vale para dinheiro")
        saida.append(
            PagamentoOut(
                pagante=p.pagante,
                forma=p.forma,
                valor_centavos=p.valor_centavos,
                recebido_centavos=recebido,
                troco_centavos=troco,
            )
        )
    return total, saida


def registrar_venda(conn: sqlite3.Connection, venda: VendaIn) -> VendaOut:
    """Grava a venda em uma transação. Mesmo uuid = mesma venda (não duplica)."""
    existente = conn.execute("SELECT id FROM vendas WHERE uuid = ?", (venda.uuid,)).fetchone()
    if existente:
        return buscar_por_id(conn, existente["id"], duplicada=True)

    total, pagamentos = validar(venda)
    troco_total = sum(p.troco_centavos for p in pagamentos)
    recebido_total = sum(
        (p.recebido_centavos if p.recebido_centavos else p.valor_centavos) for p in pagamentos
    )
    tipos = {i.tipo for i in venda.itens if i.tipo}
    agora = venda.criada_no_dispositivo_em or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    forma_legada = " + ".join(sorted({p.forma.value for p in pagamentos}))

    try:
        with conn:  # commit ou rollback automático
            cur = conn.execute(
                """INSERT INTO vendas (tipo_produto, data_venda, operador, forma_pagamento,
                       valor_recebido, troco, total, uuid, origem, device_id, status,
                       criada_no_dispositivo_em, total_centavos, troco_centavos)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'mobile', ?, 'concluida', ?, ?, ?)""",
                (
                    tipos.pop() if len(tipos) == 1 else "Diversos",
                    agora,
                    venda.operador,
                    forma_legada,
                    recebido_total / 100,
                    troco_total / 100,
                    total / 100,  # REAL em reais: mantém os relatórios do desktop funcionando
                    venda.uuid,
                    venda.device_id,
                    venda.criada_no_dispositivo_em,
                    total,
                    troco_total,
                ),
            )
            venda_id = cur.lastrowid
            for i in venda.itens:
                conn.execute(
                    """INSERT INTO venda_items (venda_id, produto_id, produto_nome, tipo,
                           quantidade, peso_kg, preco_unitario, subtotal, origem, peso_g,
                           preco_unit_centavos, subtotal_centavos)
                       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                    (
                        venda_id,
                        i.produto_id,
                        i.nome,
                        i.tipo,
                        i.quantidade,
                        (i.peso_g / 1000) if i.peso_g else None,
                        (i.preco_unit_centavos / 100) if i.preco_unit_centavos is not None else None,
                        i.subtotal_centavos / 100,
                        i.origem.value,
                        i.peso_g,
                        i.preco_unit_centavos,
                        i.subtotal_centavos,
                    ),
                )
            for p in pagamentos:
                conn.execute(
                    """INSERT INTO venda_pagamentos (venda_id, pagante, forma, valor_centavos,
                           recebido_centavos, troco_centavos) VALUES (?, ?, ?, ?, ?, ?)""",
                    (venda_id, p.pagante, p.forma.value, p.valor_centavos,
                     p.recebido_centavos, p.troco_centavos),
                )
    except sqlite3.IntegrityError:
        # Dois envios simultâneos do mesmo uuid: o segundo devolve a venda já gravada.
        existente = conn.execute("SELECT id FROM vendas WHERE uuid = ?", (venda.uuid,)).fetchone()
        if existente:
            return buscar_por_id(conn, existente["id"], duplicada=True)
        raise

    return buscar_por_id(conn, venda_id)


def buscar_por_id(conn: sqlite3.Connection, venda_id: int, duplicada: bool = False) -> VendaOut:
    v = conn.execute("SELECT * FROM vendas WHERE id = ?", (venda_id,)).fetchone()
    itens = [
        ItemIn(
            produto_id=r["produto_id"],
            nome=r["produto_nome"],
            tipo=r["tipo"] or "",
            origem=r["origem"] or "manual",
            quantidade=r["quantidade"],
            peso_g=r["peso_g"],
            preco_unit_centavos=r["preco_unit_centavos"],
            subtotal_centavos=r["subtotal_centavos"],
        )
        for r in conn.execute("SELECT * FROM venda_items WHERE venda_id = ? ORDER BY id", (venda_id,))
    ]
    pagamentos = [
        PagamentoOut(
            pagante=r["pagante"],
            forma=r["forma"],
            valor_centavos=r["valor_centavos"],
            recebido_centavos=r["recebido_centavos"],
            troco_centavos=r["troco_centavos"],
        )
        for r in conn.execute(
            "SELECT * FROM venda_pagamentos WHERE venda_id = ? ORDER BY id", (venda_id,)
        )
    ]
    return VendaOut(
        id=v["id"],
        uuid=v["uuid"],
        operador=v["operador"],
        data_venda=v["data_venda"],
        total_centavos=v["total_centavos"],
        troco_centavos=v["troco_centavos"] or 0,
        itens=itens,
        pagamentos=pagamentos,
        duplicada=duplicada,
    )


def buscar_por_uuid(conn: sqlite3.Connection, uuid: str) -> VendaOut | None:
    r = conn.execute("SELECT id FROM vendas WHERE uuid = ?", (uuid,)).fetchone()
    return buscar_por_id(conn, r["id"]) if r else None
