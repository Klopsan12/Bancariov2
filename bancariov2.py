import textwrap


def menu():
    menu = """\n
        ================ Sistema Bancario ================
        1 - Digite [d]\t para Depositar um valor
        2 - Digite [s]\t para Sacar um valor
        3 - Digite [e]\t para retirar o Extrato
        4 - Digite [nc]\t para criar uma Nova Conta
        5 - Digite [nu]\t para criar Novo Usuário
        6 - Digite [q]\t para Encerrar o sistema
        ==================================================
        => """
    return input(textwrap.dedent(menu))
def depositar(saldo, valor, extrato, /):
    if valor > 0:
        extrato.append(valor)
        saldo += valor
        print("Deposito feito com sucesso!")
    else:
        print("Informe um valor valido")
    return saldo, extrato

def sacar(*, saldo, valor, extrato, limite, numero_saques, limite_saques):
    excedeu_saldo = valor > saldo
    excedeu_limite = valor > limite
    excedeu_saques = numero_saques > limite_saques

    if excedeu_saldo:
        print("Não será possível sacar o dinheiro por falta de saldo")
    elif excedeu_limite:
        print("Não será possível sacar o dinheiro. É possivel sacar no máximo R$500.00")
    elif excedeu_saques > 3:
        print("Não será possível sacar o dinheiro. O limite de saques excedido")
    elif valor > 0:
        saldo += valor
        extrato += f"Saque:\t\tR$ {valor:.2f}\n"
        numero_saques += 1
        print("Saque realizado com sucesso!")
    else: 
        print("Operação invalida! Valor informado é incompativel.")
    return saldo, extrato

def exibir_extrato(saldo, /, *, extrato):
    print("\n=====Extrato=====")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo:\t\tR$ {saldo:.2f}")
    print("=================")
def criar_usuario(usuarios):
    cpf = input("Informe o CPF: ")
    usuario = filtrar_usuario(cpf, usuarios)

    if usuario:
        print("\n Já existe um usuário com esse CPF.")
        return
    nome = input("Informe o nome completo: ")
    data_nascimento = input("Informe a data de nascimento: ")
    endereco = input("Informe o endereço: ")
    usuarios.append({"nome": nome, "data_nasimento": data_nascimento, "cpf": cpf, "endereco": endereco})
    print("Usuário cadastrado com sucesso!")
def filtrar_usuario(cpf, usuarios):
    usuarios_filtrados = [usuarios for usuario in usuarios if usuario["cpf"] == cpf]
    return usuarios_filtrados[0] if usuarios_filtrados else None
def criar_conta(agencia, numero_conta, usuarios): 
    cpf = input("Informe o CPF do usuário: ")
    usuario = filtrar_usuario(cpf, usuarios)

    if usuario:
        print("\n Conta criada com sucesso!")
        return {"agencia": agencia, "numero_conta": numero_conta, "usuario": usuario}
    print("\n Usuário não identificado.")
# def listar_contas(contas):
    for conta in contas:
        linha = f"""\
                Agência: \t{conta['agencia']}
                C/C: \t\t{conta['numero_conta']}
                Titular:\t{conta['usuario']['nome']}")###
        """
        print("=" + 10)
        print(textwrap.dedent(linha))
def main():
    LIMITE_SAQUES = 3
    AGENCIA = "0001"
    saldo = 0
    limite = 500
    extrato = []
    numero_saques = 0
    usuarios = []
    contas = []
    cont_conta = 0
    while True:
        tecla = menu()

        if tecla == 'd':
            valor = float(input("Digite o valor a ser depositado: "))
            saldo, extrato = depositar(saldo, valor, extrato)
        
        elif tecla == 's':
            valor = float(input("Digite o valor a ser sacado: "))

            saldo, extrato = sacar(
                saldo=saldo,
                valor=valor,
                extrato=extrato,
                limite=limite,
                numero_saques=numero_saques,
                limite_saques=LIMITE_SAQUES,
                 )

        elif tecla == 'e':
            exibir_extrato(saldo, extrato=extrato)
        
        elif tecla == "nu":
            criar_usuario(usuarios)
        
        elif tecla == "nc":
            numero_conta = len(contas) + 1
            conta = criar_conta(AGENCIA, numero_conta, usuarios)
            
            if conta:
                contas.append(conta)
                cont_conta += 1
        
#         elif tecla == "lc":
#             listar_contas(contas)###
        
        elif tecla == 'q':
            print('Programa encerrado.')
            break
        
        else:
            print("Tecla invalida, digite novamente.")
main()