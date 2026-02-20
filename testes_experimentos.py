"""
testes_experimentos.py
======================
Bateria de testes automatizados para os seis algoritmos de casamento de padrões.
"""

import random
import string

from funcoes_busca import (
    algoritmo_forca_bruta,
    algoritmo_rabin_karp,
    algoritmo_kmp,
    algoritmo_boyer_moore,
    algoritmo_boyer_moore_horspool,
    algoritmo_boyer_moore_horspool_sunday,
)
from utils import (
    gerar_texto_aleatorio,
    gerar_texto_repetitivo,
    extrair_padrao_do_texto,
    medir_execucao,
    imprimir_cabecalho_cenario,
    imprimir_linha,
    SEPARADOR,
)

# Mapeamento nome → função
ALGORITMOS: list[tuple[str, callable]] = [
    ("Força Bruta",                  algoritmo_forca_bruta),
    ("Rabin-Karp",                   algoritmo_rabin_karp),
    ("KMP",                          algoritmo_kmp),
    ("Boyer-Moore",                  algoritmo_boyer_moore),
    ("Boyer-Moore-Horspool",         algoritmo_boyer_moore_horspool),
    ("Boyer-Moore-Horspool-Sunday",  algoritmo_boyer_moore_horspool_sunday),
]


# ---------------------------------------------------------------------------
# Executor de cenário
# ---------------------------------------------------------------------------

def executar_cenario(titulo: str, texto: str, padrao: str,
                     verificar_contra: list[int] | None = None) -> None:
    """
    Executa todos os algoritmos para o par (texto, padrao) e exibe os resultados.

    Se `verificar_contra` for fornecido, compara o resultado de cada algoritmo
    com essa lista de referência e emite avisos em caso de divergência.
    """
    imprimir_cabecalho_cenario(titulo, texto, padrao)

    referencia = verificar_contra
    for nome, func in ALGORITMOS:
        posicoes, comparacoes, tempo_ms = medir_execucao(func, texto, padrao)

        # Verifica corretude na primeira execução bem-sucedida
        if referencia is None:
            referencia = sorted(posicoes)

        ok = sorted(posicoes) == referencia
        flag = "" if ok else "  ⚠ DIVERGÊNCIA"
        imprimir_linha(nome, posicoes, comparacoes, tempo_ms)
        if flag:
            print(f"  {'':>{30}}>>> RESULTADO ESPERADO: {referencia}{flag}")

    print(SEPARADOR)


# ---------------------------------------------------------------------------
# Cenários de teste
# ---------------------------------------------------------------------------

def cenario_texto_pequeno_padrao_curto() -> None:
    texto  = "abracadabra"
    padrao = "abra"
    executar_cenario("CENÁRIO 1 – Texto pequeno, padrão curto", texto, padrao)


def cenario_texto_pequeno_padrao_ausente() -> None:
    texto  = "abracadabra"
    padrao = "xyz"
    executar_cenario("CENÁRIO 2 – Texto pequeno, padrão AUSENTE", texto, padrao)


def cenario_texto_pequeno_padrao_unico_char() -> None:
    texto  = "abracadabra"
    padrao = "a"
    executar_cenario("CENÁRIO 3 – Texto pequeno, padrão = único caractere", texto, padrao)


def cenario_texto_pequeno_padrao_repetido() -> None:
    texto  = "aaaaaaaaa"
    padrao = "aaaa"
    executar_cenario("CENÁRIO 4 – Texto repetitivo (pior caso FB/BM)", texto, padrao)


def cenario_texto_medio_frase() -> None:
    texto = (
        "O rato roeu a roupa do rei de Roma. "
        "A rainha raivosa reclamou do rei de Roma. "
        "O rei de Roma resolveu resolver o problema."
    )
    padrao = "rei de Roma"
    executar_cenario("CENÁRIO 5 – Texto médio (frase), padrão médio", texto, padrao)


def cenario_texto_medio_padrao_longo() -> None:
    texto = (
        "To be or not to be, that is the question. "
        "Whether 'tis nobler in the mind to suffer "
        "the slings and arrows of outrageous fortune, "
        "or to take arms against a sea of troubles."
    )
    padrao = "slings and arrows of outrageous fortune"
    executar_cenario("CENÁRIO 6 – Texto médio, padrão longo", texto, padrao)


def cenario_alfabeto_pequeno_medio() -> None:
    random.seed(42)
    texto  = gerar_texto_repetitivo(500, "ab")
    padrao = "ababab"
    executar_cenario("CENÁRIO 7 – Alfabeto pequeno {a,b}, texto médio", texto, padrao)


def cenario_texto_grande_aleatorio() -> None:
    random.seed(7)
    texto  = gerar_texto_aleatorio(50_000, string.ascii_lowercase)
    padrao = extrair_padrao_do_texto(texto, 12345, 8)   # padrão garantido
    executar_cenario("CENÁRIO 8 – Texto grande (50k), padrão curto (8)", texto, padrao)


def cenario_texto_grande_padrao_medio() -> None:
    random.seed(99)
    texto  = gerar_texto_aleatorio(50_000, string.printable[:70])
    padrao = extrair_padrao_do_texto(texto, 30000, 15)
    executar_cenario("CENÁRIO 9 – Texto grande (50k), padrão médio (15)", texto, padrao)


def cenario_texto_grande_padrao_ausente() -> None:
    random.seed(1)
    texto  = gerar_texto_aleatorio(50_000, string.ascii_lowercase)
    padrao = "zzzzzzzzzz"    # muito improvável no texto aleatório
    executar_cenario("CENÁRIO 10 – Texto grande, padrão ausente", texto, padrao)


def cenario_pior_caso_forca_bruta() -> None:
    """Pior caso clássico para algoritmos ingênuos: 'aaa...ab' buscando 'aaa...ab'."""
    texto  = "a" * 200 + "b"
    padrao = "a" * 20 + "b"
    executar_cenario("CENÁRIO 11 – Pior caso (texto de a's + b no final)", texto, padrao)


def cenario_padrao_igual_texto() -> None:
    texto  = "abcdefgh"
    padrao = "abcdefgh"
    executar_cenario("CENÁRIO 12 – Padrão igual ao texto inteiro", texto, padrao)


def cenario_padrao_maior_que_texto() -> None:
    texto  = "abc"
    padrao = "abcdefgh"
    executar_cenario("CENÁRIO 13 – Padrão maior que o texto", texto, padrao)


def cenario_padrão_vazio() -> None:
    texto  = "abcdef"
    padrao = ""
    executar_cenario("CENÁRIO 14 – Padrão vazio (retorna todas as posições)", texto, padrao)


def cenario_ascii_imprimivel() -> None:
    random.seed(55)
    alfabeto = string.printable[:95]  # todos os caracteres ASCII imprimíveis
    texto    = gerar_texto_aleatorio(10_000, alfabeto)
    padrao   = extrair_padrao_do_texto(texto, 5000, 10)
    executar_cenario("CENÁRIO 15 – Alfabeto grande (95 símbolos ASCII)", texto, padrao)


# ---------------------------------------------------------------------------
# Ponto de entrada
# ---------------------------------------------------------------------------

def executar_todos_os_cenarios() -> None:
    print("\n" + "=" * 78)
    print("         BATERIA COMPLETA DE TESTES – CASAMENTO DE PADRÕES")
    print("=" * 78)

    cenario_texto_pequeno_padrao_curto()
    cenario_texto_pequeno_padrao_ausente()
    cenario_texto_pequeno_padrao_unico_char()
    cenario_texto_pequeno_padrao_repetido()
    cenario_texto_medio_frase()
    cenario_texto_medio_padrao_longo()
    cenario_alfabeto_pequeno_medio()
    cenario_texto_grande_aleatorio()
    cenario_texto_grande_padrao_medio()
    cenario_texto_grande_padrao_ausente()
    cenario_pior_caso_forca_bruta()
    cenario_padrao_igual_texto()
    cenario_padrao_maior_que_texto()
    cenario_padrão_vazio()
    cenario_ascii_imprimivel()

    print("\nTodos os cenários concluídos.")


if __name__ == "__main__":
    executar_todos_os_cenarios()
