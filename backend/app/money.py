"""Dinheiro sempre em CENTAVOS INTEIROS.

Nunca use float para valores monetários: R$ 32,75 / 2 em float vira 16,375 e a
soma das partes arredondadas deixa de fechar no total.
"""


def split_equal(total_centavos: int, pessoas: int) -> list[int]:
    """Divide o total em partes iguais; a soma sempre fecha no total.

    Os centavos que sobram vão um a um para os primeiros pagantes.
    Ex.: 3275 em 2 -> [1638, 1637] (R$ 16,38 + R$ 16,37).
    """
    if pessoas < 1:
        raise ValueError("pessoas deve ser >= 1")
    if total_centavos < 0:
        raise ValueError("total não pode ser negativo")
    base, sobra = divmod(total_centavos, pessoas)
    return [base + (1 if i < sobra else 0) for i in range(pessoas)]


def troco(recebido_centavos: int, devido_centavos: int) -> int:
    """Troco a devolver no pagamento em dinheiro."""
    if recebido_centavos < devido_centavos:
        raise ValueError("valor recebido menor que o valor a pagar")
    return recebido_centavos - devido_centavos


def formatar_brl(centavos: int) -> str:
    """12345 -> 'R$ 123,45'."""
    sinal = "-" if centavos < 0 else ""
    reais, cent = divmod(abs(centavos), 100)
    return f"{sinal}R$ {reais:,}".replace(",", ".") + f",{cent:02d}"
