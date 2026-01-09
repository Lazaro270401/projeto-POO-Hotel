from reserva import Reserva
from quarto import Quarto
from cliente import Cliente
class Hotel():
    def __init__(self, nome:str, cnpj:str, telefone:str, endereco:str):
        self.nome = nome
        self.cnpj = cnpj
        self.telefone = telefone
        self.endereco = endereco
        self.lista_de_clientes = []
        self.lista_de_quartos = []
        self.lista_de_reservas = []
        self.id_unico_cliente = 0 
        self.disponibilidade = True
    def CadastradoCliente(self):
        nome = input("digite aqui o nome do cliente: ")
        email = input("digite aqui o email do cliente: ") 
        telefone = input("digite aqui o telefone do cliente: ")
        novo_cliente = Cliente(nome=nome, email=email, telefone=telefone, id_unico=self.id_unico_cliente)
        self.lista_de_clientes.append(novo_cliente)
        return "cliente cadastrado com sucesso"
    def ListarClientes(self):
        for element in self.lista_de_clientes:
            print(f"""
            INFORMAÇÕES DO CLIENTE
            NOME:{element.nome}
            E-MAIL:{element.email}
            TELEFONE:{element.telefone}                  
""")
    def EditarCliente(self):
        buscar_cliente = input("digite aqui o nome do cliente: ")
        for element in self.lista_de_clientes:
            while True:
                if element.nome == buscar_cliente:
                    menu_de_edicao = int(input(f"""
                    MENU DE EDIÇÃO DE CLIENTE
                    1 - MUDAR O NOME
                    2 - MUDAR EMAIL
                    3 - MUDAR TELEFONE
                    4 - VOLTAR  


                    """))
                    if menu_de_edicao == 1:
                        novo_nome = input("digite aqui o novo nome do cliente: ")
                        element.nome = novo_nome
                        return "o nome do cliente foi modificado com sucesso"
                    if menu_de_edicao == 2:
                        novo_email = input("digite aqui o novo email do cliente: ")
                        element.email = novo_email
                        return "o email do cliente foi modificado com sucesso: "
                    if menu_de_edicao == 3:
                        novo_telefone = input("digite aqui o novo telefone do cliente: ")
                        element.telefone = novo_telefone
                        return "o telefone do cliente foi modificado com sucesso"
                    if menu_de_edicao == 4:
                        break 
                    else: 
                        return "opção não encontrada"
    def ExcluirCliente(self):
        buscar_cliente = input("digite aqui o id único do cliente: ")
        for element in self.lista_de_clientes:
            if element.id_unico_cliente == buscar_cliente:
                self.lista_de_clientes.remove(element)
                return "item excluído com sucesso"
    def CadastrarQuarto(self):
        numero = input("digite aqui número do quarto que está sendo cadastrado: ")
        preco = float(input("digite aqui o preço do quarto: "))
        tipo_de_quarto = input("digite aqui qual o tipo do quarto em questão: ")
        novo_quarto = Quarto(numero=numero, tipo_de_quarto=tipo_de_quarto, preco=preco, disponibilidade=True)
        self.lista_de_quartos.append(novo_quarto)
        return "novo quatro cadastrado"

    def listarQuarto(self):
        for element in self.lista_de_quartos:
            print(f"""
        INFORMAÇÕES DO QUARTO
        NÚMERO: {element.numero}
        tipo de quarto: {element.tipo_de_quarto}
        PREÇO: {element.preco}
        """)

    def EditarQuarto(self):
        buscar_quarto = input("digite aqui o número do quarto que deseja editar: ")
        for element in self.lista_de_quartos:
            if element.numero == buscar_quarto:
                while True:
                    menu = input(f"""
                MENU DE EDIÇÃO DE QUARTO
                1 - NÚMERO 
                2 - TIPO
                3 - PREÇO
                4 - DISPONIBILIDADE
                5 - VOLTAR 





""")
                    if menu == "1":
                        novo_numero = input("digite aqui o novo número: ")
                        element.numero = novo_numero
                        return "número modificado com sucesso"
                    if menu == "2":
                        novo_tipo = input("digite aqui o novo nome para o tipo de quarto: ")
                        element.tipo_de_quarto = novo_tipo
                        return "novo nome esse para o tipo de quarto"
                    if menu == "3":
                        novo_preco = float(input("digite um novo preço para o quarto: "))
                        element.preco = novo_preco
                        return "preço do quarto modificado com sucesso"
                    if menu == "4":
                        if element.disponibilidade == True:
                            element.disponibilidade = False
                            return "o quarto foi reservado"
                        elif element.disponibilidade == False:
                            element.disponibilidade = True
                            return "o quarto está disponível no momento"
                        else:
                            return "opção não encontrada"
                    if menu == "5":
                        break
                    else:
                        return "opção não encontrada"

    def excluirQuarto(self):
        procurar_quarto = input("digite aqui o número do quarto que deseja excluir")   
        for element in self.lista_de_quartos:
            if element.numero == procurar_quarto:
                self.lista_de_quartos.remove(element)   
                return "item excluído com sucesso"         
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
        