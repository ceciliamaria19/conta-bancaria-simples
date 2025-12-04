class Conta:
    def __init__(self, numero: int, saldo: float):
        self.numero = numero
        self.saldo = saldo
        self.limite = 100
        self.extrato = []
    
    def getNumero(self):
        return self.numero
    
    def getSaldo(self):
        return self.saldo + self.limite
    
    def getLimite(self):
        return self.limite

    def registrar_operacao(self, valor):
        if len(self.extrato) < 10:
            self.extrato.append(valor)
            return True
        return False

    def sacar(self, valor: float):
        if valor <= 0:
            return False
        
        if valor > self.saldo + self.limite:
            return False
        
        self.saldo -= valor
        self.registrar_operacao(-valor)
        return True

    def depositar(self, valor: float):
        if valor <= 0:
            return False
        
        self.saldo += valor
        self.registrar_operacao(+valor)
        return True

    def transferir(self, destino, valor: float):
        if valor <= 0:
            return False
        
        if valor > self.saldo + self.limite:
            return False
        
        self.saldo -= valor
        destino.saldo += valor

        self.registrar_operacao(-valor)

        return True

    def verExtrato(self):
        return self.extrato