#Função para adicionar na agenda
def adicionar_contato(agenda,nome,telefone,email,favorito=False):
    contato = {'nome':nome, 'telefone':telefone, 'email':email, 'favorito':favorito}
    agenda.append(contato)
    return

#Função para editar contato
def editar_contato(agenda):
    indice = int(input('Qual contato quer atualizar: '))
    indice_ajustado = indice - 1
    if 0<= indice_ajustado > len(agenda):
        print('[Opção indisponivel!]\n')
    else:
        while True:
            print('Atualizar: ')
            print('1 - nome')
            print('2 - telefone')
            print('3 - email')
            print('4 - sair')

            escolha = int(input(': '))
            if escolha == 1:
                nome = input('nome: ')
                agenda[indice_ajustado]['nome'] = nome

            elif escolha == 2:
                telefone = input('telefone: ')
                agenda[indice_ajustado]['telefone'] = telefone

            elif escolha == 3:
                email = input('email: ')
                agenda[indice_ajustado]['email'] = email

            elif escolha == 4:
                break

            else:
                print('[Opção indisponivel!]')

#Função para mostrar contatos
def mostrar_contatos(agenda):
    for indice,contato in enumerate(agenda,start=1):
        print(f'----Contato: {indice}----')
        for chave,valor in contato.items():
            print(f'{chave}: {valor}')
        print()

#Função para marcar/desmarcar como favorito
def favoritar_desfavoritar(agenda,indice_contato):
    indice_ajustado = indice_contato - 1
    if 0<= indice_ajustado > len(agenda):
        print('[Opção indisponivel!]\n')
    else:
        agenda[indice_ajustado]['favorito'] = not agenda[indice_ajustado]['favorito']

#Função para excluir contato
def excluir_contato(agenda,indice_contato):
    indice_ajustado = indice_contato - 1
    if 0<= indice_ajustado > len(agenda):
        print('[Opção indisponivel!]\n')
    else:
        del agenda[indice_contato-1]

#Função para mostrar favoritos
def favoritos(agenda):
        for indice, contato in enumerate(agenda, start=1):
            if contato['favorito']:
                print(f'----Contato: {indice}----')
                for chave, valor in contato.items():
                        print(f'{chave}: {valor}')
                print()


