from datetime import date


# Interface Transacao
class Transacao:
    def registrar(self, conta):
        raise NotImplementedError("Método abstrato, implementar nas subclasses.")



# Classes de Transações
class Deposito(Transacao):
    def _init_(self, valor: float):
        self.valor = valor

    def registrar(self, conta):
        conta.depositar(self.valor)


class Saque(Transacao):
    def _init_(self, valor: float):
        self.valor = valor

    def registrar(self, conta):
        conta.sacar(self.valor)



# Histórico de Transações
class Historico:
    def _init_(self):
        self.transacoes = []

    def adicionar_transacao(self, transacao: Transacao):
        self.transacoes.append(transacao)



# Conta
class Conta:
    def _init_(self, cliente, numero: int, agencia: str):
        self.saldo = 0.0
        self.numero = numero
        self.agencia = agencia
        self.cliente = cliente
        self.historico = Historico()

    def saldo_atual(self) -> float:
        return self.saldo

    def sacar(self, valor: float) -> bool:
        if valor <= self.saldo:
            self.saldo -= valor
            self.historico.adicionar_transacao(Saque(valor))
            return True
        return False

    def depositar(self, valor: float) -> bool:
        if valor > 0:
            self.saldo += valor
            self.historico.adicionar_transacao(Deposito(valor))
            return True
        return False

    @classmethod
    def nova_conta(cls, cliente, numero: int, agencia: str):
        return cls(cliente, numero, agencia)



# Conta Corrente
class ContaCorrente(Conta):
    def _init_(self, cliente, numero: int, agencia: str, limite: float, limite_saques: int):
        super()._init_(cliente, numero, agencia)
        self.limite = limite
        self.limite_saques = limite_saques



# Cliente
class Cliente:
    def _init_(self, endereco: str):
        self.endereco = endereco
        self.contas = []

    def realizar_transacao(self, conta: Conta, transacao: Transacao):
        transacao.registrar(conta)

    def adicionar_conta(self, conta: Conta):
        self.contas.append(conta)



# Pessoa Física
class PessoaFisica(Cliente):
    def _init_(self, nome: str, cpf: str, data_nascimento: date, endereco: str):
        super()._init_(endereco)
        self.nome = nome
        self.cpf = cpf
        self.data_nascimento = data_nascimento