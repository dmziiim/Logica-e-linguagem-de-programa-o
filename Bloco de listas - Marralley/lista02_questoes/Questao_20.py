# Questao 20
def exibir_nome_do_programa():
    """Exibe, de forma destacada, o nome do sistema.

    Parametros: nenhum.
    Retorno: nenhum.
    """
    print("=" * 40)
    print("   SISTEMA DE GERENCIAMENTO ACADEMICO")
    print("=" * 40)


def exibir_menu():
    """Exibe ao usuario as opcoes disponiveis no sistema.

    Parametros: nenhum.
    Retorno: nenhum.
    """
    print("========= SISTEMA ACADEMICO =========")
    print("1 - Cadastrar estudante")
    print("2 - Listar estudantes")
    print("3 - Alterar situacao")
    print("0 - Sair")
    print("=====================================")


def cadastrar_estudante():
    """Exibe a mensagem da opcao Cadastrar estudante.

    Parametros: nenhum.
    Retorno: nenhum.
    """
    print("Opcao Cadastrar estudante selecionada.")


def listar_estudantes():
    """Exibe a mensagem da opcao Listar estudantes.

    Parametros: nenhum.
    Retorno: nenhum.
    """
    print("Opcao Listar estudantes selecionada.")


def alterar_situacao_estudante():
    """Exibe a mensagem da opcao Alterar situacao.

    Parametros: nenhum.
    Retorno: nenhum.
    """
    print("Opcao Alterar situacao selecionada.")


def opcao_invalida():
    """Informa ao usuario que a opcao escolhida nao existe.

    Parametros: nenhum.
    Retorno: nenhum.
    """
    print("Opcao invalida: a opcao escolhida nao existe.")


def finalizar_programa():
    """Informa que o sistema esta sendo encerrado.

    Parametros: nenhum.
    Retorno: nenhum.
    """
    print("O sistema esta sendo encerrado...")


def main():
    """Coordena a execucao do programa.

    Apresenta o nome do sistema e o menu, solicita uma opcao ao usuario e
    chama a funcao correspondente. Repete ate que a opcao 0 (Sair) seja escolhida.

    Parametros: nenhum.
    Retorno: nenhum.
    """
    exibir_nome_do_programa()
    while True:
        exibir_menu()
        opcao = input("Escolha uma opcao: ").strip()
        if opcao == "1":
            cadastrar_estudante()
        elif opcao == "2":
            listar_estudantes()
        elif opcao == "3":
            alterar_situacao_estudante()
        elif opcao == "0":
            finalizar_programa()
            break
        else:
            opcao_invalida()


main()
