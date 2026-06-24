import os

restaurantes = [{'nome': 'Comida de Mae', 'categoria': 'Brasileira', 'ativo': False},
                {'nome': 'Pizza do Zé', 'categoria': 'Italiana', 'ativo': True}]





def exibir_nome_do_programa():

    print("""
╭━━━╮╱╱╭╮╱╱╱╱╱╱╱╭━━━╮
┃╭━╮┃╱╱┃┃╱╱╱╱╱╱╱┃╭━━╯
┃╰━━┳━━┫╰━┳━━┳━╮┃╰━━┳╮╭┳━━┳━┳━━┳━━┳━━╮
╰━━╮┃╭╮┃╭╮┃╭╮┃╭╯┃╭━━┻╋╋┫╭╮┃╭┫┃━┫━━┫━━┫
┃╰━╯┃╭╮┃╰╯┃╰╯┃┃╱┃╰━━┳╋╋┫╰╯┃┃┃┃━╋━━┣━━┃
╰━━━┻╯╰┻━━┻━━┻╯╱╰━━━┻╯╰┫╭━┻╯╰━━┻━━┻━━╯
╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱┃┃
╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╰╯
      """)

    print('Bem-vindo ao Sabor Express!\n')


def exibir_menu():
    print('1. Cadastrar restaurante')
    print('2. Listar restaurantes')
    print('3. Alterar Status do Restaurante')    
    print('4. Sair\n')

def finalizar_programa():
    os.system('cls')
    print('Encerrando o programa...\n')

def opcao_invalida():
    print('Opção inválida. Por favor, tente novamente.\n')
    voltar_menu()

def voltar_menu():
    input('Pressione Enter para continuar...')
    main()

def exibir_subtitulo(texto):
    os.system('cls')
    linha = '*' * (len(texto) + 4)
    print(linha)
    print(texto)
    print(linha)
    print()


def escolher_opcao():
    try:
        option = int(input('Digite a opção desejada: '))
        print(f'Opção selecionada: {option}')
        match option:
            case 1: 
                cadastrar_restaurante()
            case 2: 
                listar_restaurantes()
            case 3: 
                alterar_status_restaurante()

            case 4:
                finalizar_programa()  
            case _:
                opcao_invalida()
    except:
        opcao_invalida()
    

def cadastrar_restaurante():
    ''' Função para cadastrar um novo restaurante. Solicita o nome e a categoria do restaurante,
      e adiciona um novo dicionário à lista de restaurantes. 
      O status do restaurante é definido como "desativado" por padrão.
      
    Inputs:
    - nome_do_restaurante: O nome do restaurante a ser cadastrado.
    - categoria_do_restaurante: A categoria do restaurante a ser cadastrado.

    Outputs:
    - Adiciona um novo restaurante à lista de restaurantes e exibe uma mensagem de sucesso. 

      '''
    os.system('cls')
    exibir_subtitulo('Cadastro de restaurante')
    nome_do_restaurante = input('Digite o nome do restaurante: ')
    categoria_do_restaurante = input(f'Digite a categoria do restaurante, {nome_do_restaurante}: ')
    dados_do_restaurante = {'nome': nome_do_restaurante, 'categoria': categoria_do_restaurante, 'ativo': False}
    restaurantes.append(dados_do_restaurante)
    print(f'Restaurante {nome_do_restaurante} cadastrado com sucesso!')
    voltar_menu()

    

def listar_restaurantes():
    os.system('cls')
    exibir_subtitulo('Listagem de restaurantes')


    for restaurante in restaurantes:
        nome_restaurante = restaurante['nome']
        categoria_restaurante = restaurante['categoria']
        ativo_restaurante = 'ativo' if restaurante['ativo'] else 'desativado'

        print(f'- {nome_restaurante.ljust(20)}| {categoria_restaurante.ljust(20)}  | {ativo_restaurante}')
              
        
    voltar_menu()


def alterar_status_restaurante():
    os.system('cls')
    exibir_subtitulo('Alterar o estado do restaurante')
    nome_do_restaurante = input('Digite o nome do restaurante que deseja alterar o estado: ')
    restaurante_encontrado = False


    for restaurante in restaurantes:
        if restaurante['nome'] == nome_do_restaurante:
            restaurante_encontrado = True
            restaurante['ativo'] = not restaurante['ativo']
            mensagem = f'O restaurante {nome_do_restaurante} foi {"ativado" if restaurante["ativo"] else "desativado"}'
            
            print(mensagem)
        break     
          
        
    else:
        print(f'Restaurante {nome_do_restaurante} não encontrado.')
    


    
        
    voltar_menu()



def main():
    os.system('cls')
    exibir_nome_do_programa()
    exibir_menu()
    escolher_opcao()
    

if __name__ == '__main__':
    main()
