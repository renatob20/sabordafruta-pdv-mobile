from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class Forma(str, Enum):
    dinheiro = "dinheiro"
    pix = "pix"
    credito = "credito"
    debito = "debito"


class Origem(str, Enum):
    manual = "manual"
    barcode = "barcode"
    visual = "visual"
    balanca_ocr = "balanca_ocr"


class ItemIn(BaseModel):
    produto_id: Optional[int] = None
    nome: str = Field(min_length=1)
    tipo: str = ""
    origem: Origem = Origem.manual
    quantidade: Optional[int] = Field(default=None, ge=1)
    peso_g: Optional[int] = Field(default=None, ge=1)
    preco_unit_centavos: Optional[int] = Field(default=None, ge=0)
    # Para itens da balança o subtotal é o valor LIDO no visor e nunca é recalculado.
    subtotal_centavos: int = Field(ge=1)


class PagamentoIn(BaseModel):
    pagante: int = Field(default=1, ge=1, le=20)
    forma: Forma
    valor_centavos: int = Field(ge=1, description="Parte da conta paga nesta forma")
    recebido_centavos: Optional[int] = Field(
        default=None, ge=1, description="Só para dinheiro: quanto o cliente entregou"
    )


class VendaIn(BaseModel):
    uuid: str = Field(min_length=8, max_length=64, description="Gerado no celular; garante idempotência")
    operador: str = Field(min_length=1)
    device_id: Optional[str] = None
    criada_no_dispositivo_em: Optional[str] = None
    itens: list[ItemIn] = Field(min_length=1)
    pagamentos: list[PagamentoIn] = Field(min_length=1)


class PagamentoOut(BaseModel):
    pagante: int
    forma: Forma
    valor_centavos: int
    recebido_centavos: Optional[int] = None
    troco_centavos: int = 0


class VendaOut(BaseModel):
    id: int
    uuid: str
    operador: str
    data_venda: str
    total_centavos: int
    troco_centavos: int
    itens: list[ItemIn]
    pagamentos: list[PagamentoOut]
    duplicada: bool = False
