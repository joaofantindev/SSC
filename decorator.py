import time
from functools import wraps

def medir__tempo(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        execution_time = end_time - start_time
        print(f"Tempo de execução da função '{func.__name__}': {execution_time:.6f} segundos")
        return result
    return wrapper

@medir__tempo
def consulta_lenta():
    time.sleep(2)  # Simula uma operação lenta
    return "Resultado da consulta lenta"

# *args e **kwargs aceita qualquer coisa
