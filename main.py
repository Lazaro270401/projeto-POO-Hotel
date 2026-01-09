from hotel import Hotel
hotel1 = Hotel(nome="Abel lanches", cnpj="666", telefone="859856330356", endereco="Rua Roberto Carlos 666 Caucaia")
while True:
    menu = int(input(f"""
    1 - gerenciador de clientes
    2 - gerenciador de quartos
    3 - gerenciador de reservas
    4 - voltar
    """))
    match menu:
        case 1:
            menu_cliente = int(input(f"""
                        MENU DOS CLIENTES
                        1 - cadastrar cliente
                        2 - editar cliente
                        3 - excluir cliente
                        4 - listar clientes
                        5 - voltar
                                            
                """) )
            match menu_cliente:
                case 1:
                    print(hotel1.CadastradoCliente())
                case 2:
                    print(hotel1.EditarCliente())
                case 3:
                    print(hotel1.ExcluirCliente())
                case 4:
                    print(hotel1.ListarClientes())
                case 5:
                    break
        case 2:
            menu_quartos = int(input(f"""
            MENU DOS QUARTOS
            1 - cadastrar quartos
            2 - listar quartos
            3 - editar quartos
            4 - excluir quarto
            5 - voltar
""") )                   
            match menu_quartos:
                case 1:
                    print(hotel1.CadastrarQuarto())
                case 2:
                    print(hotel1.listarQuarto())
                case 3:
                    print(hotel1.EditarQuarto())
                case 4:
                    print(hotel1.excluirQuarto())
                case 5:
                    break        
        case 3:
            menu_reservas = int(input(f"""
            MENU DE RESERVAS
            1 - cadastrar reserva
            2 - listar reserva
            3 - editar reserva
            4 - excluir reserva
            5 - voltar
        """))   
            match menu_reservas:
                case 1:
                    print(hotel1.CadastrarReserva())
                case 2:
                    print(hotel1.ListarReservas())
                case 3:
                    print(hotel1.EditarReserva())
                case 4:
                    print(hotel1.ExcluirReserva())
                case 5:
                    break
                
        case 4:
            break
    
