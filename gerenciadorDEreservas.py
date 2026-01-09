from cliente import Cliente
from quarto import Quarto
from reserva import Reserva
class GerenciadorDeReservas():
    def __init__(self, disponibilidade:bool):
        self.lista_de_reservas = []
        self.lista_de_clientes = []
        self.disponibilidade = disponibilidade
    def CadastrarReserva(self):
        efetuar_reserva = Reserva(dono_reserva=Cliente, quarto_reservado=Quarto, status_reserva=True)
        self.lista_de_reservas.append(efetuar_reserva)
        return "cadastro feito com sucesso"
    def ListarReservas(self):
        for element in self.lista_de_reservas:
            print(f"""
        LISTA DE RESERVAS
        dono da reserva: {element.dono_reserva}
        quarto reservado: {element.quarto_reservado}
        status da reserva: {element.status_reserva}
        """)
        return "essa é a lista das reservas"
    def EditarReserva(self):
        buscar_reserva = input("digite aqui o quarto reservado: ")
        for element in self.lista_de_reservas:
            while True:
                if element.quarto_reservado == buscar_reserva:
                    menu_edicao_reservas = input(f"""
                    ESCOLHA A OPÇÃO QUE DESEJA SER MODIFICADA NA RESERVA
                    1 - dono da reserva 
                    2 - quarto reservado 
                    3 - status da reserva
                    4 - voltar  
                    """)
                    if menu_edicao_reservas == "1":
                        novo_dono = input("digite aqui o nome do novo dono da reserva: ")
                        element.dono_reserva = novo_dono
                        return "dono da reserva modificado"
                    if menu_edicao_reservas == "2":
                        mudar_quarto = input("digite qual o novo quarto: ")
                        element.quarto_reservado = mudar_quarto
                        return "o quarto foi modificado"
                    if menu_edicao_reservas == "3":
                        if self.disponibilidade == True:
                            element.status_reserva = False
                            return "a reserva foi desfeita"
                        if self.disponibilidade == False:
                            element.status_reserva = True
                            return "a reserva foi feita com sucesso"
                    if menu_edicao_reservas == "4":
                        break
                    else:
                        return "opção não encontrada"
                return "modificação feita com sucesso"   



    def ExcluirReserva(self):
        procurar_reserva = input("digite aqui quarto que foi reservado: ")
        for element in self.lista_de_reservas:
            if element.quarto_reservado.numero == procurar_reserva:
                self.lista_de_reservas.remove(element)
            return "a reserva foi excluída com sucesso"