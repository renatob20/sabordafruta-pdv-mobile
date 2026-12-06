import pytest

from app import money


def test_divisao_do_exemplo_do_prototipo():
    # R$ 32,75 em 2 pessoas: o protótipo mostrava 16,38 + 16,38 = 32,76 (errado).
    assert money.split_equal(3275, 2) == [1638, 1637]


def test_divisao_com_dizima():
    assert money.split_equal(1000, 3) == [334, 333, 333]


@pytest.mark.parametrize("total", [1, 99, 1000, 3275, 12345, 99999])
@pytest.mark.parametrize("pessoas", [1, 2, 3, 4, 5, 6])
def test_soma_das_partes_sempre_fecha(total, pessoas):
    partes = money.split_equal(total, pessoas)
    assert len(partes) == pessoas
    assert sum(partes) == total
    assert max(partes) - min(partes) <= 1


def test_troco_do_exemplo():
    # Conta de R$ 18,75 paga com R$ 20,00.
    assert money.troco(2000, 1875) == 125


def test_troco_recebido_menor_que_devido():
    with pytest.raises(ValueError):
        money.troco(1000, 1875)


def test_formatar_brl():
    assert money.formatar_brl(125) == "R$ 1,25"
    assert money.formatar_brl(1234567) == "R$ 12.345,67"
    assert money.formatar_brl(5) == "R$ 0,05"
