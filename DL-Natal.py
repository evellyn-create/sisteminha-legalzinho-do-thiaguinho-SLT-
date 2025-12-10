# ============================
# CLASSES (POO)
# ============================

class Lixo:
    def __init__(self, tipo, risco):
        self.tipo = tipo
        self.__risco = risco  # Encapsulado

    def get_risco(self):
        return self.__risco

    def calcular_risco(self):  # Polimorfismo (será sobrescrito)
        return self.__risco


class LixoOrganico(Lixo):
    def calcular_risco(self):
        return self.get_risco()


class LixoReciclavel(Lixo):
    def calcular_risco(self):
        return self.get_risco()


class LixoPerigoso(Lixo):
    def calcular_risco(self):
        return self.get_risco() 


class Ocorrencia:
    contador = 1

    def __init__(self, local, lixo):
        self.id = Ocorrencia.contador
        Ocorrencia.contador += 1

        self.local = local
        self.lixo = lixo
        self.status = "Pendente"

    def resolver(self):
        self.status = "Resolvido"

    def mostrar(self):
        return (
            f"ID: {self.id} | Local: {self.local} | "
            f"Tipo: {self.lixo.tipo} | Risco: {self.lixo.calcular_risco():.1f} | "
            f"Status: {self.status}"
        )


# ============================
# SISTEMA
# ============================

class Sistema:
    def __init__(self):
        self.ocorrencias = []

    def registrar_ocorrencia(self):
        print("\n=== Registrar Ocorrência ===")
        local = input("Digite o nome do local/bairro: ")

        # Validação simples
        if local.strip() == "":
            print("Local inválido.")
            return

        print("\nTipos de lixo:")
        print("1 - Orgânico")
        print("2 - Reciclável")
        print("3 - Perigoso")

        try:
            tipo_opcao = int(input("Escolha o tipo de lixo: "))
        except:
            print("Opção inválida.")
            return

        if tipo_opcao not in [1, 2, 3]:
            print("Tipo inválido.")
            return

        try:
            risco = float(input("Nível de risco (0 a 10): "))
        except:
            print("Valor inválido.")
            return

        if not 0 <= risco <= 10:
            print("Risco fora do intervalo.")
            return

        # Criando objeto Lixo
        if tipo_opcao == 1:
            lixo = LixoOrganico("Orgânico", risco)
        elif tipo_opcao == 2:
            lixo = LixoReciclavel("Reciclável", risco)
        else:
            lixo = LixoPerigoso("Perigoso", risco)

        # Criando ocorrência (associação)
        ocorrencia = Ocorrencia(local, lixo)
        self.ocorrencias.append(ocorrencia)

        print("Ocorrência registrada com sucesso!")

    def listar_ocorrencias(self):
        print("\n=== Ocorrências Registradas ===")
        if not self.ocorrencias:
            print("Nenhuma ocorrência encontrada.")
            return

        for ocorrencia in self.ocorrencias:
            print(ocorrencia.mostrar())

    def resolver_ocorrencia(self):
        self.listar_ocorrencias()

        try:
            oc_id = int(input("\nDigite o ID da ocorrência para resolver: "))
        except:
            print("ID inválido.")
            return

        for oc in self.ocorrencias:
            if oc.id == oc_id:
                oc.resolver()
                print("Ocorrência marcada como resolvida!")
                return

        print("Ocorrência não encontrada.")

    def relatorio(self):
        print("\n=== Relatório Geral ===")
        pendentes = sum(1 for oc in self.ocorrencias if oc.status == "Pendente")
        resolvidas = sum(1 for oc in self.ocorrencias if oc.status == "Resolvido")

        print(f"Total de ocorrências: {len(self.ocorrencias)}")
        print(f"Pendente: {pendentes}")
        print(f"Resolvido: {resolvidas}")

    def menu(self):
        while True:
            print("\n===== MENU PRINCIPAL =====")
            print("1 - Registrar ocorrência")
            print("2 - Listar ocorrências")
            print("3 - Resolver ocorrência")
            print("4 - Gerar relatório")
            print("5 - Sair")

            opcao = input("Escolha uma opção: ")

            if opcao == "1":
                self.registrar_ocorrencia()
            elif opcao == "2":
                self.listar_ocorrencias()
            elif opcao == "3":
                self.resolver_ocorrencia()
            elif opcao == "4":
                self.relatorio()
            elif opcao == "5":
                print("Saindo...")
                break
            else:
                print("Opção inválida.")


# ============================
# INICIANDO O SISTEMA
# ============================

sistema = Sistema()
sistema.menu()