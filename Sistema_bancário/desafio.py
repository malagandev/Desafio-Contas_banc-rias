# Variáveis globais
usuarios = {}
contas = {}
saldo = 0.0

def menu_principal():
    print('===== MENU INICIAL =====')
    print('1. Criar uma conta')
    print('2. Vincular conta corrente')
    print('3. Entrar na conta')
    print('0. Sair')
    return int(input('Digite a opção: '))

def menu_conta():
    print('\n===== MENU CONTA =====')
    print('1. Depósito')
    print('2. Saque')
    print('3. Extrato')
    print('0. Sair')
    return int(input('Digite a opção: '))

def criar_conta():
    nome = input('Digite seu nome: ')
    cpf = input('Digite seu CPF: ')
    if cpf in usuarios:
        print('❌ CPF já cadastrado!')
    else:
        usuarios[cpf] = nome
        print('✅ Conta criada com sucesso!')

def vincular_conta_corrente():
    cpf = input('Digite o CPF da conta criada: ')
    if cpf in usuarios:
        numero_conta = len(contas) + 1
        contas[numero_conta] = cpf
        print(f'✅ Conta corrente vinculada com sucesso! Número da conta: {numero_conta}')
    else:
        print('❌ CPF não encontrado. Crie uma conta primeiro.')

def entrar_conta():
    global saldo
    cpf = input('Digite o CPF: ')
    conta_encontrada = None
    for numero, dono in contas.items():
        if dono == cpf:
            conta_encontrada = numero
            break

    if not conta_encontrada:
        print('❌ Conta não encontrada ou não vinculada.')
        return

    print(f'✅ Bem-vindo(a), {usuarios[cpf]}!')
    while True:
        opcao = menu_conta()
        if opcao == 1:
            valor = float(input('Valor do depósito: R$ '))
            saldo += valor
            print(f'✅ Depósito de R$ {valor:.2f} realizado!')
        elif opcao == 2:
            valor = float(input('Valor do saque: R$ '))
            if valor <= saldo:
                saldo -= valor
                print(f'✅ Saque de R$ {valor:.2f} realizado!')
            else:
                print('❌ Saldo insuficiente.')
        elif opcao == 3:
            print(f'📄 Seu saldo atual é de R$ {saldo:.2f}')
        elif opcao == 0:
            print('👋 Saindo da conta...')
            break
        else:
            print('❌ Opção inválida.')

def tela_login():
    while True:
        opcao = menu_principal()
        if opcao == 1:
            criar_conta()
        elif opcao == 2:
            vincular_conta_corrente()
        elif opcao == 3:
            entrar_conta()
        elif opcao == 0:
            print('👋 Encerrando o sistema.')
            break
        else:
            print('❌ Opção inválida.')

# Início do programa
tela_login()
