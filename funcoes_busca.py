"""
funcoes_busca.py
================
Implementação dos seis algoritmos de casamento de padrões.
Cada função retorna uma tupla (lista_de_posições, número_de_comparações).
"""


# ---------------------------------------------------------------------------
# 1. Força Bruta
# ---------------------------------------------------------------------------

def algoritmo_forca_bruta(texto: str, padrao: str) -> tuple[list[int], int]:
    """
    Busca ingênua (Força Bruta): desliza o padrão caractere a caractere sobre
    o texto, verificando cada posição explicitamente.

    Parâmetros:
        texto  (str): texto onde a busca é realizada.
        padrao (str): padrão a ser encontrado.

    Retorno:
        (posicoes, comparacoes)
        posicoes    – lista de índices iniciais onde o padrão ocorre.
        comparacoes – número total de comparações entre caracteres.

    Complexidade:
        Pior caso  O(n * m)  –  n = len(texto), m = len(padrao)
        Médio caso O(n)      (alfabetos grandes)
    """
    n = len(texto)
    m = len(padrao)
    posicoes: list[int] = []
    comparacoes = 0

    if m == 0:
        return list(range(n + 1)), 0

    for i in range(n - m + 1):          # janela deslizante
        j = 0
        while j < m:
            comparacoes += 1
            if texto[i + j] != padrao[j]:
                break
            j += 1
        if j == m:                       # todos os caracteres bateram
            posicoes.append(i)

    return posicoes, comparacoes


# ---------------------------------------------------------------------------
# 2. Rabin-Karp
# ---------------------------------------------------------------------------

def algoritmo_rabin_karp(texto: str, padrao: str,
                         base: int = 256,
                         modulo: int = 1_000_000_007) -> tuple[list[int], int]:
    """
    Rabin-Karp com hash rolling (janela deslizante de hash polinomial).

    A hash de uma janela w[0..m-1] é calculada como:
        H = (w[0]*base^(m-1) + w[1]*base^(m-2) + ... + w[m-1]) % modulo

    Ao deslizar a janela um passo à direita, a nova hash é obtida em O(1):
        H_novo = (H_velho - texto[i]*base^(m-1)) * base + texto[i+m]

    Quando as hashes coincidem, faz verificação explícita para evitar
    colisões espúrias.

    Parâmetros:
        texto  (str): texto onde a busca é realizada.
        padrao (str): padrão a ser encontrado.
        base   (int): base do polinômio hash (padrão 256).
        modulo (int): módulo primo para limitar o tamanho da hash.

    Retorno:
        (posicoes, comparacoes)

    Complexidade:
        Médio/Melhor O(n + m)
        Pior caso    O(n * m)  (muitas colisões)
    """
    n = len(texto)
    m = len(padrao)
    posicoes: list[int] = []
    comparacoes = 0

    if m == 0:
        return list(range(n + 1)), 0
    if m > n:
        return [], 0

    # base^(m-1) mod modulo – usado para remover o caractere mais à esquerda
    base_m = pow(base, m - 1, modulo)

    # Calcula hashes iniciais do padrão e da primeira janela do texto
    hash_padrao = 0
    hash_janela = 0
    for k in range(m):
        hash_padrao = (hash_padrao * base + ord(padrao[k])) % modulo
        hash_janela = (hash_janela * base + ord(texto[k])) % modulo

    for i in range(n - m + 1):
        if hash_janela == hash_padrao:
            # Verificação explícita para descartar colisões
            match = True
            for j in range(m):
                comparacoes += 1
                if texto[i + j] != padrao[j]:
                    match = False
                    break
            if match:
                posicoes.append(i)

        # Atualiza a hash rolling para a próxima janela
        if i < n - m:
            hash_janela = (
                (hash_janela - ord(texto[i]) * base_m) * base
                + ord(texto[i + m])
            ) % modulo
            # Garante valor não-negativo
            if hash_janela < 0:
                hash_janela += modulo

    return posicoes, comparacoes


# ---------------------------------------------------------------------------
# 3. Knuth-Morris-Pratt (KMP)
# ---------------------------------------------------------------------------

def _construir_tabela_prefixo(padrao: str) -> list[int]:
    """
    Constrói a função de falha (tabela de prefixo) para o KMP.

    falha[j] = comprimento do maior prefixo próprio do padrão[0..j]
               que também é sufixo.

    Exemplo:  padrão = "ababc"
              falha  = [0, 0, 1, 2, 0]
    """
    m = len(padrao)
    falha = [0] * m
    k = 0          # comprimento do prefixo atual
    j = 1

    while j < m:
        if padrao[j] == padrao[k]:
            k += 1
            falha[j] = k
            j += 1
        elif k > 0:
            # Recua pelo link de falha sem avançar j
            k = falha[k - 1]
        else:
            falha[j] = 0
            j += 1

    return falha


def algoritmo_kmp(texto: str, padrao: str) -> tuple[list[int], int]:
    """
    Knuth-Morris-Pratt: usa a tabela de prefixo (função de falha) para
    nunca retroceder no texto, garantindo complexidade linear.

    Parâmetros:
        texto  (str): texto onde a busca é realizada.
        padrao (str): padrão a ser encontrado.

    Retorno:
        (posicoes, comparacoes)

    Complexidade:
        Pré-processamento O(m)
        Busca             O(n)
        Total             O(n + m)
    """
    n = len(texto)
    m = len(padrao)
    posicoes: list[int] = []
    comparacoes = 0

    if m == 0:
        return list(range(n + 1)), 0

    falha = _construir_tabela_prefixo(padrao)

    j = 0   # índice no padrão
    i = 0   # índice no texto

    while i < n:
        comparacoes += 1
        if texto[i] == padrao[j]:
            i += 1
            j += 1
            if j == m:                       # ocorrência encontrada
                posicoes.append(i - j)
                j = falha[j - 1]             # continua usando o link de falha
        else:
            if j > 0:
                j = falha[j - 1]             # avança pelo link de falha
            else:
                i += 1                       # sem avanço possível, avança no texto

    return posicoes, comparacoes


# ---------------------------------------------------------------------------
# 4. Boyer-Moore (mau-caractere + bom-sufixo)
# ---------------------------------------------------------------------------

def _tabela_mau_caractere(padrao: str) -> dict[str, int]:
    """
    Heurística do mau-caractere para Boyer-Moore.

    Para cada caractere c, armazena a posição mais à direita de c no padrão
    (excluindo a posição m-1). Se c não aparece no padrão, retorna -1.
    """
    m = len(padrao)
    tabela: dict[str, int] = {}
    for i in range(m - 1):          # exclui última posição
        tabela[padrao[i]] = i
    return tabela


def _tabela_bom_sufixo(padrao: str) -> list[int]:
    """
    Heurística do bom-sufixo para Boyer-Moore.

    turno[j] = deslocamento quando a comparação falhou na posição j-1 do padrão.

    Implementação em duas fases:
      Fase 1 – Para cada posição j, encontra o maior deslocamento s tal que
               padrao[j..m-1] == padrao[j-s..m-1-s] (ocorrência interna do sufixo).
      Fase 2 – Cobre o caso em que apenas um prefixo do padrão coincide com
               um sufixo do sufixo combinado.
    """
    m = len(padrao)
    turno = [m] * (m + 1)           # deslocamento mínimo = m (descarta tudo)
    borda = [0] * (m + 1)           # borda[i]: início da borda de padrao[i..m-1]

    # Fase 1 – calcula bordas da direita para a esquerda
    i = m
    j = m + 1
    borda[i] = j
    while i > 0:
        while j <= m and padrao[i - 1] != padrao[j - 1]:
            if turno[j] == m:
                turno[j] = j - i    # registra o menor deslocamento para este j
            j = borda[j]
        i -= 1
        j -= 1
        borda[i] = j

    # Fase 2 – cobre prefixos que também são sufixos
    j = borda[0]
    for i in range(m + 1):
        if turno[i] == m:
            turno[i] = j
        if i == j:
            j = borda[j]

    return turno


def algoritmo_boyer_moore(texto: str, padrao: str) -> tuple[list[int], int]:
    """
    Boyer-Moore completo com ambas as heurísticas:
      - Mau-caractere: salta baseado no caractere do texto que causou falha.
      - Bom-sufixo   : salta baseado no sufixo que já foi combinado.

    Usa o maior salto entre as duas heurísticas.

    Parâmetros:
        texto  (str): texto onde a busca é realizada.
        padrao (str): padrão a ser encontrado.

    Retorno:
        (posicoes, comparacoes)

    Complexidade:
        Pré-processamento O(m + sigma)  (sigma = tamanho do alfabeto)
        Melhor caso       O(n / m)
        Pior caso         O(n * m)  (padrões com muitas repetições, sem bom-sufixo)
        Com bom-sufixo    O(n)      garantido
    """
    n = len(texto)
    m = len(padrao)
    posicoes: list[int] = []
    comparacoes = 0

    if m == 0:
        return list(range(n + 1)), 0
    if m > n:
        return [], 0

    mc = _tabela_mau_caractere(padrao)
    gs = _tabela_bom_sufixo(padrao)

    i = 0   # posição inicial da janela no texto

    while i <= n - m:
        j = m - 1   # compara da direita para a esquerda

        while j >= 0:
            comparacoes += 1
            if padrao[j] == texto[i + j]:
                j -= 1
            else:
                break

        if j < 0:
            posicoes.append(i)
            i += gs[0]                           # desloca pelo bom-sufixo
        else:
            # Mau-caractere: posição da última ocorrência do caractere errado
            mc_shift = j - mc.get(texto[i + j], -1)
            # Bom-sufixo: deslocamento pré-calculado
            gs_shift = gs[j + 1]
            i += max(mc_shift, gs_shift)

    return posicoes, comparacoes


# ---------------------------------------------------------------------------
# 5. Boyer-Moore-Horspool
# ---------------------------------------------------------------------------

def _tabela_horspool(padrao: str) -> dict[str, int]:
    """
    Tabela de mau-caractere simplificada para Horspool.

    Para cada caractere c, armazena a distância da sua última ocorrência
    até o final do padrão (excluindo a última posição do padrão).
    Se c não aparece no padrão, o deslocamento é m.
    """
    m = len(padrao)
    tabela: dict[str, int] = {}
    for i in range(m - 1):          # todos exceto o último caractere
        tabela[padrao[i]] = m - 1 - i
    return tabela


def algoritmo_boyer_moore_horspool(texto: str, padrao: str) -> tuple[list[int], int]:
    """
    Boyer-Moore-Horspool: versão simplificada do Boyer-Moore que usa apenas
    a heurística do mau-caractere baseada no último caractere da janela.

    A comparação é feita da direita para a esquerda, mas o deslocamento
    considera apenas o caractere alinhado com o último caractere do padrão.

    Parâmetros:
        texto  (str): texto onde a busca é realizada.
        padrao (str): padrão a ser encontrado.

    Retorno:
        (posicoes, comparacoes)

    Complexidade:
        Pré-processamento O(m + sigma)
        Médio             O(n / m)
        Pior caso         O(n * m)
    """
    n = len(texto)
    m = len(padrao)
    posicoes: list[int] = []
    comparacoes = 0

    if m == 0:
        return list(range(n + 1)), 0
    if m > n:
        return [], 0

    tabela = _tabela_horspool(padrao)

    i = 0
    while i <= n - m:
        j = m - 1

        while j >= 0:
            comparacoes += 1
            if texto[i + j] == padrao[j]:
                j -= 1
            else:
                break

        if j < 0:
            posicoes.append(i)

        # Deslocamento baseado no caractere na posição i + m - 1 do texto
        i += tabela.get(texto[i + m - 1], m)

    return posicoes, comparacoes


# ---------------------------------------------------------------------------
# 6. Boyer-Moore-Horspool-Sunday
# ---------------------------------------------------------------------------

def _tabela_sunday(padrao: str) -> dict[str, int]:
    """
    Tabela de deslocamento para o algoritmo Sunday.

    Para cada caractere c, armazena m + 1 - posição_mais_à_direita_em_padrao.
    Se c não está no padrão, o deslocamento é m + 1 (pula toda a janela + 1).
    """
    m = len(padrao)
    tabela: dict[str, int] = {}
    for i in range(m):
        tabela[padrao[i]] = m - i   # sobrescreve para manter a mais à direita
    return tabela


def algoritmo_boyer_moore_horspool_sunday(texto: str, padrao: str) -> tuple[list[int], int]:
    """
    Boyer-Moore-Horspool-Sunday (algoritmo de Sunday):
    Extensão do Horspool que, ao deslocar, considera o caractere imediatamente
    após o fim da janela atual (posição i + m no texto). Esse caractere *deve*
    estar presente no padrão para que qualquer alinhamento futuro seja válido.

    Parâmetros:
        texto  (str): texto onde a busca é realizada.
        padrao (str): padrão a ser encontrado.

    Retorno:
        (posicoes, comparacoes)

    Complexidade:
        Médio/Melhor O(n / m)
        Pior caso    O(n * m)
    """
    n = len(texto)
    m = len(padrao)
    posicoes: list[int] = []
    comparacoes = 0

    if m == 0:
        return list(range(n + 1)), 0
    if m > n:
        return [], 0

    tabela = _tabela_sunday(padrao)

    i = 0
    while i <= n - m:
        j = 0

        while j < m:
            comparacoes += 1
            if texto[i + j] == padrao[j]:
                j += 1
            else:
                break

        if j == m:
            posicoes.append(i)

        # Caractere logo após a janela (posição i + m)
        if i + m < n:
            c = texto[i + m]
            i += tabela.get(c, m + 1)
        else:
            break   # não há caractere após a última janela possível

    return posicoes, comparacoes
