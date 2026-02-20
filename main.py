"""
main.py
=======
Ponto de entrada principal do projeto de casamento de padrões.

Estrutura do projeto:
    main.py                – este arquivo
    funcoes_busca.py       – implementação dos seis algoritmos
    testes_experimentos.py – bateria automatizada de testes
    utils.py               – utilitários (geração de texto, formatação)

Execução:
    python main.py
"""

from testes_experimentos import executar_todos_os_cenarios

if __name__ == "__main__":
    executar_todos_os_cenarios()
