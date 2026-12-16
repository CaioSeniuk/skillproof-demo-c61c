"""Etapa 3: estatísticas."""


def stats(numbers: list[int | float], decimals: int) -> dict[str, int | float]:
    """Devolve `{"min", "max", "mean"}`, com a média arredondada em `decimals` casas.

    Levante `ValueError` para uma lista vazia.
    """
    if not numbers:
        raise ValueError("a lista de números não pode ser vazia")

    return {
        "min": min(numbers),
        "max": max(numbers),
        "mean": round(sum(numbers) / len(numbers), decimals),
    }