def linhas_do_log(caminho):
    with open(caminho, encoding="utf-8") as arquivo:
        for linha in arquivo:
            yield linha.strip()
            # essa linha serve pra remver espaços em branco
            # yield é mais leve que return, nao armazena tudo na memoria

for erro in linhas_do_log("erros.log"):
    print(erro)

# o with open fecha o arquivo sozinho
