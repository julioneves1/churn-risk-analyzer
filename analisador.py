import csv

class Cliente:
    def __init__(self, cliente_id, nome, dias_sem_login, chamados_abertos, nps, meses_como_cliente):
        self.cliente_id = cliente_id
        self.nome = nome
        self.dias_sem_login = int(dias_sem_login)
        self.chamados_abertos = int(chamados_abertos)
        self.nps = int(nps)
        self.meses_como_cliente = int(meses_como_cliente)

    def calcular_risco(self):
        score = 0

        if self.dias_sem_login > 30:
            score += 2
        elif self.dias_sem_login >= 15:
            score += 1

        if self.chamados_abertos >= 3:
            score += 2
        elif self.chamados_abertos >= 1:
            score += 1

        if self.nps <= 7:
            score += 2
        elif self.nps == 8:
            score += 1

        if self.meses_como_cliente < 3:
            score += 1

        if score >= 4:
            nivel = "Alto"
        elif score >= 2:
            nivel = "Médio"
        else:
            nivel = "Baixo"

        return score, nivel
        
def main():
    print("Analisador de Risco de Churn")
    print("-----------------------------")

    with open("clients.csv", newline="", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        clientes = []
        for linha in leitor: 
            cliente = Cliente(**linha)
            clientes.append(cliente)

        for c in clientes:
            score, nivel = c.calcular_risco()
            print(f"{c.nome} - Risco: {nivel} (score: {score})")

if __name__ == "__main__":
    main()
