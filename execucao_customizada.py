#crie seus proprios erros para dar nomes claros ao que deu errado
class ConfigInvalida1(Exception):
    pass
# pass = literamente n faz porra nenhuma, é só pra deixar a funcao valida

class ArquivoSensivel(Exception):
    def __init__(self, caminho):
        super().__init__(f"Arquivo protegido: {caminho}")
        self.caminho = caminho

def ler_config(dados: dict) -> str:
    if "host" not in dados:
        raise ConfigInvalida1("falta o campo 'host'")
    return dados["host"]

try:
    ler_config({})
except ConfigInvalida1 as e:
    print("Erro de config:", e)



# outro exemplo de erro customizado
class ConfigInvalida(Exception):
    pass

def conectar(dados):
    if "host" not in dados:
        raise ConfigInvalida("Host não informado")

    if "port" not in dados:
        raise ConfigInvalida("Porta não informada")

    print(f"Conectando em {dados['host']}:{dados['port']}")

try:
    conectar({
        "port": 8080
    })

except ConfigInvalida as erro:
    print(f"Falha na configuração: {erro}")