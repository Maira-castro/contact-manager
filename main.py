from armazenamento import salvar_dados, carregar_dados
import agenda as ag
def sistema():

    dados = carregar_dados()
    agenda = dados['agenda']

    while True:
        print('\n======  Seja bem vindo(a) essas suas opções na agenda  ======')
        print('1 - Adicionar contato')
        print('2 - Editar contato')
        print('3 - Deletar contato')
        print('4 - Marcar/desmarcar como favorito')
        print('5 - Ver todos os contatos')
        print('6 - Ver favoritos')
        print('0 - Sair e salvar')

        escolha = int(input('Qual opção você escolhe: '))

        if escolha == 1:
            nome = input('Nome: ')
            telefone = input('Telefone: ')
            email = input('Email: ')
            ag.adicionar_contato(agenda,nome,telefone,email)

        elif escolha == 2:
            ag.mostrar_contatos(agenda)
            ag.editar_contato(agenda)
            ag.mostrar_contatos(agenda)

        elif escolha == 3:
            ag.mostrar_contatos(agenda)
            indice = int(input('Qual contato quer apagar: '))
            ag.excluir_contato(agenda,indice)

        elif escolha == 4:
            ag.mostrar_contatos(agenda)
            indice_contato = int(input('Qual contato você quer favoritar/desfavoritar? '))
            ag.favoritar_desfavoritar(agenda,indice_contato)
            ag.mostrar_contatos(agenda)

        elif escolha == 5:
            ag.mostrar_contatos(agenda)

        elif escolha == 6:
            ag.favoritos(agenda)

        elif escolha == 0:
            salvar_dados(agenda)
            print('[Encerrando programa..]')
            break

        else:
            print('\n[Opção indisponivel!]')
sistema()