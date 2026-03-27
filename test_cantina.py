from cantina import calcular_total, validar_pedido
import pytest


def test_calcular_total_basico():
    assert calcular_total(3, 2.50) == 7.5


def test_validar_pedido_valido():
    assert validar_pedido("Coxinha", 2, 4.0) == "Pedido válido"


def test_validar_pedido_sem_item():
    assert validar_pedido("", 1, 3.0) == "Pedido inválido"

def test_calcular_total_grande():
    assert calcular_total(10, 1.50) == 15.0


def test_validar_quantidade_zero():
    assert validar_pedido("Salgado", 0, 2.0) == "Pedido inválido"


@pytest.mark.xfail  # TESTE COM FALHA PROPOSITAL
def test_validar_preco_negativo():
    assert validar_pedido("Refrigerante", 2, -1.50) == "Pedido válido"