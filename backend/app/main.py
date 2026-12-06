from contextlib import closing

from fastapi import Depends, FastAPI, HTTPException, Response

from .db import DEFAULT_DB, connect, ensure_schema
from .schemas import VendaIn, VendaOut
from .services import sales_service
from .services.sales_service import RegraDeNegocioErro

VERSAO = "0.1.0"


def create_app(db_path: str = DEFAULT_DB) -> FastAPI:
    app = FastAPI(title="PDV Sabor da Fruta — API", version=VERSAO)

    with closing(connect(db_path)) as conn:
        ensure_schema(conn)

    def get_conn():
        conn = connect(db_path)
        try:
            yield conn
        finally:
            conn.close()

    @app.get("/saude")
    def saude():
        return {"status": "ok", "versao": VERSAO}

    @app.get("/produtos")
    def listar_produtos(conn=Depends(get_conn)):
        rows = conn.execute(
            "SELECT id, nome, tipo, sabor, preco, estoque FROM produtos ORDER BY tipo, nome"
        ).fetchall()
        return [
            {
                "id": r["id"],
                "nome": r["nome"],
                "tipo": r["tipo"],
                "sabor": r["sabor"],
                "preco_centavos": round(r["preco"] * 100),
            }
            for r in rows
        ]

    @app.post("/vendas", response_model=VendaOut, status_code=201)
    def criar_venda(venda: VendaIn, response: Response, conn=Depends(get_conn)):
        try:
            resultado = sales_service.registrar_venda(conn, venda)
        except RegraDeNegocioErro as e:
            raise HTTPException(status_code=422, detail=str(e)) from e
        if resultado.duplicada:
            response.status_code = 200  # reenvio da mesma venda: nada é gravado de novo
        return resultado

    @app.get("/vendas/{uuid}", response_model=VendaOut)
    def consultar_venda(uuid: str, conn=Depends(get_conn)):
        venda = sales_service.buscar_por_uuid(conn, uuid)
        if not venda:
            raise HTTPException(status_code=404, detail="Venda não encontrada")
        return venda

    return app


app = create_app()
