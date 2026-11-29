# é um objeto que sabe abrir e fechar algo

from contextlib import contextmanager
import time

@contextmanager
def cronometro(titulo):
    inicio = time.perf_counter() # marca o inicio
    try: 
        yield
    finally:
        print(f"{titulo}: {time.perf_counter() - inicio:.5f} segundos") # marca o fim e calcula o tempo

with cronometro("Processamento de dados"):
    time.sleep(2)  # Simula um processamento demorado
    print("Processamento concluído.")
