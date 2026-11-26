import pytest

from src.pedido import calcular_total

from src.pedido import calcular_taxa_entrega


def test_calcula_total_de_varios_itens():
    # Arrange
    itens = [
        {"preco": 20, "quantidade": 2},
        {"preco": 10, "quantidade": 1},
    ]

    # Act
    total = calcular_total(itens)

    # Assert
    assert total == 50


def test_retorna_zero_quando_lista_esta_vazia():
    # Arrange
    itens = []

    # Act
    total = calcular_total(itens)

    # Assert
    assert total == 0


def test_rejeita_item_com_preco_zero():
    itens = [{"preco": 0, "quantidade": 1}]

    with pytest.raises(ValueError, match="preco"):
        calcular_total(itens)


def test_rejeita_item_com_quantidade_zero():
    itens = [{"preco": 20, "quantidade": 0}]

    with pytest.raises(ValueError, match="quantidade"):
        calcular_total(itens)

def test_taxa_de_5_reais_ate_3km():
    taxa = calcular_taxa_entrega(2, 50)
    assert taxa == 5

def test_taxa_com_km_excedente_acima_de_3km():
    taxa = calcular_taxa_entrega(4, 50)
    assert taxa == 7

def test_entrega_gratis_para_pedido_de_100_ou_mais():
    taxa = calcular_taxa_entrega(5, 100)
    assert taxa == 0