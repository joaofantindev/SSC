def linhas_do_log(caminho):
    with open(caminho, encoding="utf-8") as arquivo:
        for linha in arquivo:
            yield linha.strip()
            # essa linha serve pra remver espaços em branco
            # yield é mais leve que return, nao armazena tudo na memoria


# with open, subsitui um close()
for erro in linhas_do_log("erros.log"):
    print(erro)

# o with open fecha o arquivo sozinho

def caralho(seila):
    with open(seila, encoding="utf-8") as arquivo:
        for linha in arquivo:
            yield linha.strip()


            # yield transforma num gerador
            # pausa e volta aonde parou, não armazena nada
            # o return armazena tudo na memoria, o yield não
            # ele entrega um valor por vez, é bom para
            # arquivos grandes, pois nao carrega tudo de uma vez