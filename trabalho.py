#LUCAS VIEIRA SOUSA 
#UNIVERSIDADE DE MOGI DAS CRUZES | ENGENHARIA DE SOFTWARE
#SOFTWARE BÁSICO

# IMPORTANDO AS BIBLIOTECAS NECESSÁRIAS
from tabulate import tabulate
from datetime import datetime
from colorama import Fore, Back, Style, init
from colorama import Fore, Style
import colorama
import calendar
from rich.console import Console
from rich.table import Table
colorama.init()
init(autoreset=True)

while True:
    # 
    # INICIO DA TABELA
    texto = '''                                                                                              
  `7MMF'                                              ,gM""bg      `7MMF'  `7MMF'            mm             `7MM  
    MM                                                8MI  ,8        MM      MM              MM               MM  
    MM        `7MM  `7MM   ,p6"bo   ,6"Yb.  ,pP"Ybd    WMp,"         MM      MM   ,pW"Wq.  mmMMmm   .gP"Ya    MM  
    MM          MM    MM  6M'  OO  8)   MM  8I   `"   ,gPMN.  jM"'   MMmmmmmmMM  6W'   `Wb   MM    ,M'   Yb   MM  
    MM      ,   MM    MM  8M        ,pm9MM  `YMMMa.  ,M.  YMp.M'     MM      MM  8M     M8   MM    8M""""""   MM  
    MM     ,M   MM    MM  YM.    , 8M   MM  L.   I8  8Mp   ,MMp      MM      MM  YA.   ,A9   MM    YM.    ,   MM  
  .JMMmmmmMMM   Mbod"YML.  YMbmd'  `Moo9^Yo.M9mmmP'  `YMbmm'`MMm. . JMML.  .JMML. `Ybmd9'    `Mbmo  `Mbmmd' .JMML.
    '''
    
    print(Fore.BLUE + texto + Style.RESET_ALL)

        # TABELA CRIADA USANDO A BIBLIOTECA TABULATE
    from tabulate import tabulate

    # Definindo códigos de cores ANSI
    class Colors:
        HEADER = '\033[95m'
        BLUE = '\033[94m'
        GREEN = '\033[92m'
        YELLOW = '\033[93m'
        RED = '\033[91m'
        RESET = '\033[0m'

    # Dados da tabela
    tabela = [
        [f"{Colors.HEADER}Quantidade de pessoas no apartamento{Colors.RESET}", 
        f"{Colors.HEADER}Diária tipo 1 (R$){Colors.RESET}", 
        f"{Colors.HEADER}Diária tipo 2 (R$){Colors.RESET}"],
        [f"{Colors.BLUE}1{Colors.RESET}", f"{Colors.GREEN}20.00{Colors.RESET}", f"{Colors.GREEN}25.00{Colors.RESET}"],
        [f"{Colors.BLUE}2{Colors.RESET}", f"{Colors.GREEN}28.00{Colors.RESET}", f"{Colors.GREEN}34.00{Colors.RESET}"],
        [f"{Colors.BLUE}3{Colors.RESET}", f"{Colors.GREEN}35.00{Colors.RESET}", f"{Colors.GREEN}42.00{Colors.RESET}"],
        [f"{Colors.BLUE}4{Colors.RESET}", f"{Colors.GREEN}42.00{Colors.RESET}", f"{Colors.GREEN}50.00{Colors.RESET}"],
        [f"{Colors.BLUE}5{Colors.RESET}", f"{Colors.GREEN}48.00{Colors.RESET}", f"{Colors.GREEN}57.00{Colors.RESET}"],
        [f"{Colors.BLUE}6{Colors.RESET}", f"{Colors.GREEN}53.00{Colors.RESET}", f"{Colors.GREEN}63.00{Colors.RESET}"]
    ]

    # Imprimindo a tabela
    print(tabulate(tabela, tablefmt="grid"))

  
    enter = input('''                       Seja bem vindo ao site!
                    PRECIONE ENTER PARA CONTINUAR
    ''')

    nome = input("Digite seu nome:")
    cpf = input("Digite seu CPF:")
    num = input("Digite seu número de telefone:")

    def mostrar_calendarios(ano):
        # Lista de meses de abril (4) a setembro (9)
        meses = range(10, 13)

        # Gera os calendários para os meses especificados
        calendarios = [calendar.month(ano, mes).splitlines() for mes in meses]

        # Imprime os cabeçalhos dos meses
        cabeçalhos = [calendar.month_name[mes] for mes in meses]
        print("  ".join(f"{cabecalho:^20}" for cabecalho in cabeçalhos))

        # Imprime os calendários lado a lado
        for linhas in zip(*calendarios):
            linha_formatada = "  ".join(f"{linha:<20}" for linha in linhas)
            print(linha_formatada)

    # Exemplo de uso
    mostrar_calendarios(2025)
    
    from datetime import datetime

    def calcular_dias():
        while True:
            try:
                # Solicita ao usuário a data inicial
                data_inicial_str = input(Fore.GREEN + f'''ESCOLHA UMA DATA ENTRE OUTUBRO E DEZEMBRO
Digite a data inicial (dd/mm/aaaa):''' + Style.RESET_ALL)
                # Converte a string em objeto de data
                data_inicial = datetime.strptime(data_inicial_str, "%d/%m/%Y")
                break  # Sai do loop se a data for válida
            except ValueError:
                print("Data inválida. Por favor, insira a data no formato dd/mm/aaaa.")

        while True:
            try:
                # Solicita ao usuário a data final
                data_final_str = input(Fore.RED + f"Digite a data final (formato: dd/mm/aaaa): " + Style.RESET_ALL)
                # Converte a string em objeto de data
                data_final = datetime.strptime(data_final_str, "%d/%m/%Y")
                break  # Sai do loop se a data for válida
            except ValueError:
                print(Fore.RED + f"Data inválida. Por favor, insira a data no formato dd/mm/aaaa." + Style.RESET_ALL)

        # Calcula a diferença em dias
        diferenca = (data_final - data_inicial).days

        # Exibe o resultado
        if diferenca < 0:
            print("A data final deve ser maior que a data inicial.")
        else:
            print(Fore.BLUE + f"Você escolheu {diferenca} dias entre {data_inicial_str} e {data_final_str}." + Style.RESET_ALL)

        return diferenca  # Retorna a diferença de dias

    # Chama a função
    diferenca = calcular_dias()

    # LÓGICA DO PROGRAMA
    while True:
        try:
            qntd = int(input("Entre com a quantidade de pessoas no apartamento:"))
            if qntd < 1 or qntd > 6:
                print("Por favor, insira um número entre 1 e 6.")
                continue
            break
        except ValueError:
            print("O valor digitado não consiste em um número inteiro, olhe novamente a tabela.")

    while True:
        diaria = input("Qual o tipo da diária escolhida (tipo1 ou tipo2): ").strip().lower()
        if diaria not in ['tipo1', 'tipo2','tipo 2','tipo 1','1','2']:
            print("Por favor, insira 'tipo1' ou 'tipo2'.")
            continue
        break

    # CÁLCULO DO VALOR A SER PAGO
    if qntd == 1 and diaria in ['tipo1','tipo1','1']:
        valor = 20.00
    elif qntd == 1 and diaria in {'tipo2','tipo 2','2'}:
        valor = 25.00
    elif qntd == 2 and diaria in ['tipo1','tipo1','1']:
        valor = 28.00
    elif qntd == 2 and diaria in {'tipo2','tipo 2','2'}:
        valor = 34.00
    elif qntd == 3 and diaria in ['tipo1','tipo1','1']:
        valor = 35.00
    elif qntd == 3 and diaria in {'tipo2','tipo 2','2'}:
        valor = 42.00
    elif qntd == 4 and diaria in ['tipo1','tipo1','1']:
        valor = 42.00
    elif qntd == 4 and diaria in {'tipo2','tipo 2','2'}:
        valor = 50.00
    elif qntd == 5 and diaria in ['tipo1','tipo1','1']:
        valor = 48.00
    elif qntd == 5 and diaria in {'tipo2','tipo 2','2'}:
        valor = 57.00
    elif qntd == 6 and diaria in ['tipo1','tipo1','1']:
        valor = 53.00
    elif qntd == 6 and diaria in {'tipo2','tipo 2','2'}:
        valor = 63.00
    else:
        print("Algo de errado! Olhe novamente a tabela")
        valor = None

    # COR VERDE
    if valor is not None:
        # Multiplicando o valor pela diferença de dias
        valor_total = valor * diferenca
        print(Fore.GREEN + f"O valor a ser pago é: R${valor_total:.2f}" + Style.RESET_ALL)
    relatorio = [
    ["Nome", nome],
    ["CPF", cpf],
    ["Telefone", num],
    ["Quantidade de pessoas", qntd],
    ["Diária escolhida", diaria],
    ["Dias de hospedagem", diferenca],
    ["Valor diário (R$)", valor],
    ["Valor total a pagar (R$)", valor_total]                                                           
    ]

    # Imprime o relatório em formato tabular
    print("\nRelatório Final:")
    print(tabulate(relatorio, headers=["Campo", "Valor"], tablefmt="grid"))


    # DECISÃO SE O USUÁRIO QUERER OU NÃO CONTINUAR
    while True:
        cont = input("Deseja continuar (S/N)? ")
        if cont in ['s', 'S','sim']:  
            print("Reiniciando o programa...")
            break  
        elif cont in ['n', 'N','não']:  
            print("Programa encerrado. Até logo!")
            exit()  
        else:
            print("Por favor, insira 'S' para sim ou 'N' para não.")
