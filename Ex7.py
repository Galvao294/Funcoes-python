class ContaBancaria:
    def __init__(self, titular, numero_conta, saldo=0):
        self.titular = titular
        self.numero_conta = numero_conta
        self.saldo = saldo

    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
            print(f"Depósito de R${valor:.2f} realizado.")
        else:
            print("Valor inválido para depósito.")

    def sacar(self, valor):
        if valor <= 0:
            print("Valor inválido para saque.")
        elif valor > self.saldo:
            print("Saldo insuficiente.")
        else:
            self.saldo -= valor
            print(f"Saque de R${valor:.2f} realizado.")

    def exibir_extrato(self):
        print(f"Titular: {self.titular}")
        print(f"Conta: {self.numero_conta}")
        print(f"Saldo atual: R${self.saldo:.2f}")
        print("-" * 30)


# Criando duas contas
conta1 = ContaBancaria("Ana", "001")
conta2 = ContaBancaria("Bruno", "002", 500)

# Operações na conta 1
conta1.depositar(200)
conta1.sacar(50)
conta1.exibir_extrato()

# Operações na conta 2
conta2.sacar(100)
conta2.depositar(300)
conta2.exibir_extrato()