# gerador
# def erros_recentes(caminho, limite=5):
#     with open(caminho, encoding="utf-8") as arquivo:
#         linhas = list(arquivo)
#         for linha in linhas[-limite:]:
#             if "ERRO" in linha:
#                 yield linha.strip()
#             
# FAZENDO CERTO
from collections import deque

def erros_recentes(caminho, limite=5):
    with open(caminho, encoding="utf-8") as arquivo:

        ultimos_erros = deque(maxlen=limite)

        for linha in arquivo:
            if "ERRO" in linha:
                ultimos_erros.append(linha.strip())

        for erro in ultimos_erros:
            yield erro


contador = 0

for erro in erros_recentes("erros.log", 3):
    print(erro)
    contador += 1

print(f"\nTotal de erros: {contador}")