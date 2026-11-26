"""Regras de negocio relacionadas ao calculo de pedidos."""


def validar_item(item: dict) -> None:
    """Valida preco e quantidade de um item.

    Raises:
        ValueError: se o preco ou a quantidade nao forem positivos.
    """
    if item["preco"] <= 0:
        raise ValueError("O preco deve ser positivo.")

    if item["quantidade"] <= 0:
        raise ValueError("A quantidade deve ser positiva.")


def calcular_total(itens: list[dict]) -> float:
    """Calcula o total do pedido.

    Uma lista vazia resulta em total igual a zero.
    """
    total = 0

    for item in itens:
        validar_item(item)
        total += item["preco"] * item["quantidade"]

    return total


TAXA_BASE = 5
KM_INCLUSOS = 3
VALOR_KM_EXTRA = 2
PEDIDO_ENTREGA_GRATIS = 100


def calcular_taxa_entrega(distancia_km, total_pedido):
    """Calcula a taxa de entrega."""
    if total_pedido >= PEDIDO_ENTREGA_GRATIS:
        return 0

    taxa = TAXA_BASE

    if distancia_km > KM_INCLUSOS:
        km_excedente = distancia_km - KM_INCLUSOS
        taxa = taxa + km_excedente * VALOR_KM_EXTRA

    return taxa
