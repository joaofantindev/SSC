#crie seus proprios erros para dar nomes claros ao que deu errado
class ConfigInvalida(Exception):
    pass

class ArquivoSensivel(Exception):
    def __init__(self, caminho):
        super().__init__(f"Arquivo protegido: {caminho}")
        self.caminho = caminho

def ler_config(dados: dict) -> str:
    if "host" not in dados:
        raise ConfigInvalida("falta o campo 'host'")
    return dados["host"]

try:
    ler_config({})
except ConfigInvalida as e:
    print("Erro de config:", e)