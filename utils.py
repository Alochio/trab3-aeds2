"""
utils.py
========
Funções auxiliares: geração de textos/padrões de teste e formatação de tabelas.
"""

import random
import string
import time
from typing import Callable


# ---------------------------------------------------------------------------
# Geradores de texto e padrão
# ---------------------------------------------------------------------------

def gerar_texto_aleatorio(tamanho: int, alfabeto: str = string.ascii_lowercase) -> str:
    """Gera uma string aleatória com o alfabeto especificado."""
    return "".join(random.choices(alfabeto, k=tamanho))


def gerar_texto_repetitivo(tamanho: int, base: str = "ab") -> str:
    """Gera texto repetindo 'base', útil para pior caso de alguns algoritmos."""
    reps = (tamanho // len(base)) + 1
    return (base * reps)[:tamanho]


def extrair_padrao_do_texto(texto: str, inicio: int, tamanho: int) -> str:
    """Extrai uma substring do texto para usar como padrão garantido."""
    return texto[inicio: inicio + tamanho]


# ---------------------------------------------------------------------------
# Medição de tempo e invocação
# ---------------------------------------------------------------------------

def medir_execucao(func: Callable, texto: str, padrao: str) -> tuple[list[int], int, float]:
    """
    Executa uma função de busca e mede o tempo.

    Retorno:
        (posicoes, comparacoes, tempo_ms)
    """
    inicio = time.perf_counter()
    posicoes, comparacoes = func(texto, padrao)
    fim = time.perf_counter()
    tempo_ms = (fim - inicio) * 1000
    return posicoes, comparacoes, tempo_ms


# ---------------------------------------------------------------------------
# Formatação de tabela no console
# ---------------------------------------------------------------------------

COL_ALGO    = 30
COL_POS     = 22
COL_COMP    = 14
COL_TEMPO   = 12

CABECALHO = (
    f"{'Algoritmo':<{COL_ALGO}}"
    f"{'Posições':<{COL_POS}}"
    f"{'Comparações':>{COL_COMP}}"
    f"{'Tempo (ms)':>{COL_TEMPO}}"
)
SEPARADOR = "-" * (COL_ALGO + COL_POS + COL_COMP + COL_TEMPO)


def formatar_posicoes(posicoes: list[int], max_exibir: int = 6) -> str:
    """Exibe no máximo `max_exibir` posições para não estourar a coluna."""
    if len(posicoes) <= max_exibir:
        return str(posicoes)
    resumo = posicoes[:max_exibir]
    return f"{resumo}… ({len(posicoes)} total)"


def imprimir_linha(nome: str, posicoes: list[int], comparacoes: int, tempo_ms: float) -> None:
    pos_str = formatar_posicoes(posicoes)
    print(
        f"{nome:<{COL_ALGO}}"
        f"{pos_str:<{COL_POS}}"
        f"{comparacoes:>{COL_COMP}}"
        f"{tempo_ms:>{COL_TEMPO}.4f}"
    )


def imprimir_cabecalho_cenario(titulo: str, texto: str, padrao: str) -> None:
    print(f"\n{'=' * (COL_ALGO + COL_POS + COL_COMP + COL_TEMPO)}")
    print(f"  {titulo}")
    print(f"{'=' * (COL_ALGO + COL_POS + COL_COMP + COL_TEMPO)}")

    texto_exib = texto if len(texto) <= 40 else texto[:37] + "..."
    print(f'  Texto  : "{texto_exib}" (tamanho {len(texto)})')
    print(f'  Padrão : "{padrao}" (tamanho {len(padrao)})')
    print()
    print(CABECALHO)
    print(SEPARADOR)
