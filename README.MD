# Casamento de Padrões em Strings

Implementação de seis algoritmos clássicos de busca em strings em Python puro, com bateria de testes automatizados e exibição de resultados em tabela no console.

---

## Algoritmos implementados

| # | Algoritmo | Complexidade média |
|---|-----------|-------------------|
| 1 | Força Bruta | O(n · m) |
| 2 | Rabin-Karp | O(n + m) |
| 3 | Knuth-Morris-Pratt (KMP) | O(n + m) |
| 4 | Boyer-Moore | O(n / m) |
| 5 | Boyer-Moore-Horspool | O(n / m) |
| 6 | Boyer-Moore-Horspool-Sunday | O(n / m) |

---

## Estrutura do projeto

```
├── main.py                  # ponto de entrada — execute este arquivo
├── funcoes_busca.py         # implementação dos 6 algoritmos
├── testes_experimentos.py   # 15 cenários de teste automatizados
└── utils.py                 # geração de texto e formatação de tabela
```

---

## Requisitos

- Python **3.10+**
- Nenhuma biblioteca externa (apenas biblioteca padrão)

> Se estiver usando Python **3.7 a 3.9**, adicione a seguinte linha no topo de `funcoes_busca.py`:
> ```python
> from __future__ import annotations
> ```

---

## Como executar

```bash
# clone ou baixe os arquivos na mesma pasta, depois:
python main.py
```

---

## Exemplo de saída

```
=== CENÁRIO 1 – Texto pequeno, padrão curto ===
Texto  : "abracadabra" (tamanho 11)
Padrão : "abra" (tamanho 4)

Algoritmo                      Posições              Comparações  Tempo (ms)
------------------------------------------------------------------------------
Força Bruta                    [0, 7]                         16      0.0123
Rabin-Karp                     [0, 7]                          8      0.0236
KMP                            [0, 7]                         13      0.0112
Boyer-Moore                    [0, 7]                          9      0.0180
Boyer-Moore-Horspool           [0, 7]                          9      0.0092
Boyer-Moore-Horspool-Sunday    [0, 7]                         10      0.0090
```

---

## Testando com seus próprios valores

Crie um arquivo `meu_teste.py` na mesma pasta:

```python
from funcoes_busca import algoritmo_forca_bruta, algoritmo_kmp, algoritmo_boyer_moore

texto  = "abracadabra"   # seu texto aqui
padrao = "abra"          # seu padrão aqui

pos, cmp = algoritmo_forca_bruta(texto, padrao)
print(f"Força Bruta  → posições: {pos}, comparações: {cmp}")

pos, cmp = algoritmo_kmp(texto, padrao)
print(f"KMP          → posições: {pos}, comparações: {cmp}")

pos, cmp = algoritmo_boyer_moore(texto, padrao)
print(f"Boyer-Moore  → posições: {pos}, comparações: {cmp}")
```

```bash
python meu_teste.py
```

---

## Cenários de teste incluídos

| # | Descrição |
|---|-----------|
| 1 | Texto pequeno, padrão curto |
| 2 | Padrão ausente no texto |
| 3 | Padrão de um único caractere |
| 4 | Texto repetitivo (pior caso para FB) |
| 5 | Texto médio com frase em português |
| 6 | Texto médio com padrão longo |
| 7 | Alfabeto binário {a, b} |
| 8 | Texto grande (50k chars), padrão curto |
| 9 | Texto grande (50k chars), padrão médio |
| 10 | Texto grande, padrão ausente |
| 11 | Pior caso clássico (a^n + b) |
| 12 | Padrão igual ao texto inteiro |
| 13 | Padrão maior que o texto |
| 14 | Padrão vazio |
| 15 | Alfabeto grande (95 símbolos ASCII) |

---

## Retorno das funções

Todas as funções em `funcoes_busca.py` retornam uma tupla:

```python
(posicoes: list[int], comparacoes: int)
```

- **posicoes** — lista com os índices iniciais onde o padrão foi encontrado
- **comparacoes** — número total de comparações entre caracteres realizadas

---

## Assinatura das funções

```python
algoritmo_forca_bruta(texto, padrao)
algoritmo_rabin_karp(texto, padrao)
algoritmo_kmp(texto, padrao)
algoritmo_boyer_moore(texto, padrao)
algoritmo_boyer_moore_horspool(texto, padrao)
algoritmo_boyer_moore_horspool_sunday(texto, padrao)
```

---

## Desenvolvedor
Vinícius Alochio Santos