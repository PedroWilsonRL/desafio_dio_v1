from abc import ABC, abstractmethod
from datetime import datetime


# Transações (Interface)
class Transacao(ABC):

    @abstractmethod
    def registrar(self, conta):
        pass


# Depósito
class Deposito(Transacao):
    def __init__(self, valor):
        self.valor = valor

    def registrar(self, conta):
        if conta.depositar(self.valor):
            conta.historico.adicionar_transacao(self)


# Saque
class Saque(Transacao):
    def __init__(self, valor):
        self.valor = valor

    def registrar(self, conta):
        if conta.sacar(self.valor):
            conta.historico.adicionar_transacao(self)


# Histórico
class Historico:
    def __init__(self):
        self.transacoes = []

    def adicionar_transacao(self, transacao):
        self.transacoes.append({
            "tipo": transacao.__class__.__name__,
            "valor": transacao.valor,
            "data": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        })


# Conta
class Conta:
    def __init__(self, cliente, numero, agencia="0001"):
        self.saldo = 0.0
        self.numero = numero
        self.agencia = agencia
        self.cliente = cliente
        self.historico = Historico()

    def saldo_atual(self):
        return self.saldo

    def sacar(self, valor):
        if valor > self.saldo:
            print("Saldo insuficiente")
            return False

        self.saldo -= valor
        return True

    def depositar(self, valor):
        if valor <= 0:
            print("Valor inválido")
            return False

        self.saldo += valor
        return True


# Conta Corrente
class ContaCorrente(Conta):
    def __init__(self, cliente, numero, limite=500, limite_saques=3):
        super().__init__(cliente, numero)
        self.limite = limite
        self.limite_saques = limite_saques
        self.saques_realizados = 0

    def sacar(self, valor):
        if valor > self.limite:
            print("Valor excede o limite")
            return False

        if self.saques_realizados >= self.limite_saques:
            print("Limite de saques atingido")
            return False

        if super().sacar(valor):
            self.saques_realizados += 1
            return True

        return False


# Cliente
class Cliente:
    def __init__(self, endereco):
        self.endereco = endereco
        self.contas = []

    def realizar_transacao(self, conta, transacao):
        transacao.registrar(conta)

    def adicionar_conta(self, conta):
        self.contas.append(conta)


# Pessoa Física
class PessoaFisica(Cliente):
    def __init__(self, nome, cpf, data_nascimento, endereco):
        super().__init__(endereco)
        self.nome = nome
        self.cpf = cpf
        self.data_nascimento = data_nascimento


# EXEMPLO DE USO
if __name__ == "__main__":
    cliente = PessoaFisica("Pedro", "12345678900", "01-01-2000", "Anápolis")

    conta = ContaCorrente(cliente, numero=1)
    cliente.adicionar_conta(conta)

    deposito = Deposito(1000)
    cliente.realizar_transacao(conta, deposito)

    saque = Saque(200)
    cliente.realizar_transacao(conta, saque)

    print("Saldo:", conta.saldo_atual())
    print("Histórico:", conta.historico.transacoes)