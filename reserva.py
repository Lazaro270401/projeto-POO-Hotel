from cliente import Cliente
from quarto import Quarto
class Reserva():
    def __init__(self, dono_reserva:Cliente, quarto_reservado:Quarto):
        self.dono_reserva = dono_reserva
        self.quarto_reservado = quarto_reservado
        self.status_reserva = True


