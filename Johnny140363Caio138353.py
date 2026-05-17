'''
======== Trabalho de fundamentos de algoritimo =========
== Automatização do processo de coleta de tíquetes do RU ==

========== Nome dos integrantes do trabalho ===========
Johnny Maia Fernandes   ra: 140363
Caio Garcia   ra: 138353

'''



'''

CLASSES

'''


from enum import Enum, auto
class RelacaoUniversidade (Enum):
    '''
    Define a relação do usuario com a universidade
    '''
    ALUNO = auto()
    SERVIDOR_MEN_IGUAL_3 = auto()
    SERVIDOR_MAIOR_3 = auto()
    DOCENTE = auto()
    EXTERNO = auto()
    
class TipoPagamento (Enum):
    '''
    Define o tipo de pagamento
    '''
    DINHEIRO = auto()
    PIX = auto()
    CARTAO = auto()


from dataclasses import dataclass
@dataclass

class RegistroVenda:
    '''
    Define a estrutura do registro de venda 
    '''
    tipo_de_usuario: RelacaoUniversidade
    forma_de_pagamento: TipoPagamento
    quantidade: int
    valor_total: int


        
'''

RELATORIO

'''



def relatorio(Historico: [RegistroVenda]):
    '''
    Recebe as informações da lista *Historico* e imprime o relatório,
    chamando *receita_geral()*, *tiquetes()*, *relatorio_tiquet_usuario()*,
    *relatorio_receita_pagamento()* e após isso, retorna para o menu
    '''
    print()
    print('=====| RELATÓRIO |=====')
    print()
    print('---------------------------------------------')
    print('A receita do dia foi de: R$', receita_geral(Historico))
    print('---------------------------------------------')
    print('Foi vendido', tiquetes(Historico), 'tíquetes')
    print('---------------------------------------------')
    relatorio_tiquet_usuario (Historico)
    print('---------------------------------------------')
    relatorio_receita_pagamento (Historico)
    print('---------------------------------------------')
    menu(Historico)  




def receita_geral ( Historico : [RegistroVenda] ):
    '''
    A função soma todos os valores totais de cada venda que estão armazenadas na lista *Historico* e
    retorna o valor da receita total.
   
    Exemplos
    
    >>> receita_geral ([RegistroVenda(tipo_de_usuario=2, forma_de_pagamento=1, quantidade=5, valor_total=25),
    RegistroVenda(tipo_de_usuario=5, forma_de_pagamento=1, quantidade=4, valor_total=76),
    RegistroVenda(tipo_de_usuario=2, forma_de_pagamento=1, quantidade=6, valor_total=30)])
    131
    
    >>>receita_geral([RegistroVenda(tipo_de_usuario=5, forma_de_pagamento=3, quantidade=50, valor_total=950),
    RegistroVenda(tipo_de_usuario=2, forma_de_pagamento=2, quantidade=24, valor_total=120)])
    1070
    
    >>>receita_geral([RegistroVenda(tipo_de_usuario=1, forma_de_pagamento=2, quantidade=15, valor_total=75),
    RegistroVenda(tipo_de_usuario=4, forma_de_pagamento=3, quantidade=9, valor_total=90)])
    165
    '''
    
    receita_geral = 0
    for a in Historico:
        receita_geral = receita_geral + a.valor_total
    return receita_geral






def tiquetes ( Historico : [RegistroVenda]):
    '''
    A função soma todos os tíquetes de cada compra que estão armazenados na list *Historico* e
    retorna a quantidade total de tíquetes.
       
    Exemplos

    >>>tiquetes([RegistroVenda(tipo_de_usuario=3, forma_de_pagamento=2, quantidade=20, valor_total=200)])
    20

    >>>tiquetes([RegistroVenda(tipo_de_usuario=1, forma_de_pagamento=3, quantidade=10, valor_total=50),
    RegistroVenda(tipo_de_usuario=4, forma_de_pagamento=2, quantidade=2, valor_total=20)])
    12
    
    >>>tiquetes([RegistroVenda(tipo_de_usuario=2, forma_de_pagamento=2, quantidade=2, valor_total=10),
    RegistroVenda(tipo_de_usuario=4, forma_de_pagamento=1, quantidade=5, valor_total=50),
    RegistroVenda(tipo_de_usuario=5, forma_de_pagamento=3, quantidade=7, valor_total=133)])
    14
    '''

    tiquetes = 0
    for b in Historico:
        tiquetes = tiquetes + b.quantidade
    return tiquetes 





    
def relatorio_tiquet_usuario (Historico : [RegistroVenda]):
    '''
    Esta função recebe os valores de cada tipo de usuário armazenado na lista *Historico* e
    soma cada um deles que se repetem na lista.
    '''
    
    print('Porcentagem tíquete por usuário')
    print()
    
    total_aluno = 0
    total_serv_men = 0
    total_serv_maior = 0
    total_docente = 0
    total_externo = 0
    
    for c in Historico:
        if c.tipo_de_usuario == RelacaoUniversidade.ALUNO.value:
            total_aluno = total_aluno + c.quantidade
            
        elif c.tipo_de_usuario == RelacaoUniversidade.SERVIDOR_MEN_IGUAL_3.value:
            total_serv_men = total_serv_men + c.quantidade
            
        elif c.tipo_de_usuario == RelacaoUniversidade.SERVIDOR_MAIOR_3.value:
            total_serv_maior = total_serv_maior + c.quantidade
            
        elif c.tipo_de_usuario == RelacaoUniversidade.DOCENTE.value:
            total_docente = total_docente + c.quantidade
            
        elif c.tipo_de_usuario == RelacaoUniversidade.EXTERNO.value:
            total_externo = total_externo + c.quantidade
    
    porcentagem_tiquet_por_usuario(total_aluno, total_serv_men, total_serv_maior, total_docente, total_externo, Historico)



def porcentagem_tiquet_por_usuario(total_aluno:int, total_serv_men:int, total_serv_maior:int, total_docente:int, total_externo: int, Historico: [RegistroVenda]):
    '''
    Esta função recebe *total_aluno*, *total_serv_men*, *total_serv_maior*,
    *total_docente*, *total_externo* e uma variável j que chama a função tiquetes(),
    após isso é calculado a porcentagem de tíquetes vendidos para cada tipo de usuário.
    '''

    j = tiquetes(Historico)
       
    porc_al = round((total_aluno*100)/j, 1)
    porc_serv_men = round((total_serv_men/j)*100, 1)
    porc_serv_mai = round((total_serv_maior/j)*100, 1)
    porc_doc = round((total_docente/j)*100, 1)
    porc_externo = round((total_externo/j)*100, 1)

    imprime_grafico_tiquet_por_usuario(porc_al, porc_serv_men, porc_serv_mai, porc_doc, porc_externo)


                                       
def imprime_grafico_tiquet_por_usuario(porc_al:int, porc_serv_men:int, porc_serv_mai:int, porc_doc:int, porc_externo:int):
    '''
    Esta função recebe *porc_al* , *porc_serv_men* , *porc_serv_mai* , *porc_doc* , *porc_externo*
    e imprime o gráfico em barra de todas as porcentagens.

    Exemplos

    >>>imprime_grafico_tiquet_por_usuario(100,0,0,0,0)
    aluno:  [ |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||| ] 100 %
    servidor<=3:  [  ] 0 %
    servidor>3:  [  ] 0 %
    docente:  [  ] 0 %
    externo:  [  ] 0 %

    >>>imprime_grafico_tiquet_por_usuario(0,100,0,0,0)    
    aluno:  [  ] 0 %
    servidor<=3:  [ |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||| ] 100 %
    servidor>3:  [  ] 0 %
    docente:  [  ] 0 %
    externo:  [  ] 0 %

    >>>imprime_grafico_tiquet_por_usuario(20,10,23,27,20)
    aluno:  [ |||||||||||||||||||| ] 20 %
    servidor<=3:  [ |||||||||| ] 10 %
    servidor>3:  [ ||||||||||||||||||||||| ] 23 %
    docente:  [ ||||||||||||||||||||||||||| ] 27 %
    externo:  [ |||||||||||||||||||| ] 20 %

    >>>imprime_grafico_tiquet_por_usuario(20,20,20,20,20)
    aluno:  [ |||||||||||||||||||| ] 20 %
    servidor<=3:  [ |||||||||||||||||||| ] 20 %
    servidor>3:  [ |||||||||||||||||||| ] 20 %
    docente:  [ |||||||||||||||||||| ] 20 %
    externo:  [ |||||||||||||||||||| ] 20 %
    '''

    print('aluno: '   ,   '['   ,   int(porc_al)*'|'   ,   ']'   ,    porc_al    ,   '%')
    print('servidor<=3: '   ,  '['    ,    int(porc_serv_men)*'|'   ,   ']'   ,    porc_serv_men    ,   '%')
    print('servidor>3: '   ,    '['   ,   int(porc_serv_mai)*'|'   ,   ']'   ,    porc_serv_mai   ,   '%')
    print('docente: '   ,    '['   ,    int(porc_doc)*'|'   ,   ']'   ,    porc_doc   ,   '%')
    print('externo: '   ,    '['  ,    int(porc_externo)*'|'   ,   ']'   ,   porc_externo  ,    '%')
    
    
            
        
                      
            
def relatorio_receita_pagamento(Historico : [RegistroVenda]):
    '''
    Esta função soma todos os tipos de pagamentos armazenados na lista *Historico* e soma cada
    um deles que se repetem na lista.
    '''

    print('Porcentagem receita por pagamento')
    print()
    
    total_din = 0
    total_pix = 0
    total_cart = 0
    
    for d in Historico:
        if d.forma_de_pagamento == TipoPagamento.DINHEIRO.value:
            total_din = total_din + d.valor_total
            
        elif d.forma_de_pagamento == TipoPagamento.PIX.value:
            total_pix = total_pix + d.valor_total
            
        elif d.forma_de_pagamento == TipoPagamento.CARTAO.value:
            total_cart = total_cart + d.valor_total
            
    calculo_porcentagem_receita_por_pagamento (total_din, total_pix, total_cart, Historico)


        
def calculo_porcentagem_receita_por_pagamento (total_din: int, total_pix: int, total_cart: int, Historico: [RegistroVenda]):
    '''
    Esta função recebe *total_din* , *total_pix* , *total_cart* e uma variável k que chama a função receita_geral(),
    após isso é calculado a porcentagem da receita gerada por cada tipo de pagamento.
    

    >>> calculo_porcentagem_receita_por_pagamento(30, 20, 15,[]) 
    100
    '''
    k = receita_geral(Historico)

    porc_din = round((total_din*100)/k, 1)
    porc_pix = round((total_pix*100)/k, 1)
    porc_cart = round((total_cart*100)/k, 1)

    imprime_grafico_receita_por_pagamento(porc_din, porc_pix, porc_cart)



def imprime_grafico_receita_por_pagamento(porc_din:int, porc_pix:int, porc_cart:int):
    '''
    Esta função recebe *porc_din* , *porc_pix* , *porc_cart*  e imprime o gráfico em barra de todas as porcentagens.

    Exemplos
  
    >>> imprime_grafico_receita_por_pagamento (100,0,0)                                           
    dinheiro:  [ |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||| ] 100 %
    pix:  [  ] 0 %
    cartao:  [  ] 0 %


    >>> imprime_grafico_receita_por_pagamento (0,100,0)
    dinheiro:  [  ] 0 %
    pix:  [ |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||| ] 100 %
    cartao:  [  ] 0 %
    

    >>>  imprime_grafico_receita_por_pagamento (0,0,100)
    dinheiro:  [  ] 0 %
    pix:  [  ] 0 %
    cartao:  [ |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||| ] 100 %

    
    >>> imprime_grafico_receita_por_pagamento (23,27,50)
    dinheiro:  [ ||||||||||||||||||||||| ] 23 %
    pix:  [ ||||||||||||||||||||||||||| ] 27 %
    cartao:  [ |||||||||||||||||||||||||||||||||||||||||||||||||| ] 50 %
    
    '''
    print('dinheiro: '    ,    '['  ,   int(porc_din)*'|'  ,  ']'     ,    porc_din     ,   '%')
    print('pix: '   ,   '['   ,    int(porc_pix)*'|'  ,  ']'   ,    porc_pix    ,   '%' )
    print('cartao: '   ,    '['  ,  int(porc_cart)*'|'  ,  ']'  ,  porc_cart   ,  '%' )


    
   
'''

REGISTRO DE VENDA

'''



def registro_venda(Historico: [RegistroVenda]):
    '''
    Recebe *user*, *pay*, *quantidade*, informa o valor a ser pago, chamando a função valor_a_pagar()
    e atribui estes 4 elementos em um tipo estruturado, e os armazena em uma lista
    '''
    print(), print('==|  REGISTRO DE VENDA |=='), print()

    #Relação do cliente
    print('Opções de usuário: '),
    print( '(1) Aluno ', '(2) Servidor <= 3 ', '(3) Servidor > 3 ', '(4) Dicente ', '(5) Externo ')
    user = int(input('Tipo de usuário:'))

    #Forma de pagamento do cliente
    print(), print('Opções de pagamento: ')
    print( '(1) Dinheiro', '(2) PIX', '(3) Cartão')
    pay = int(input('Forma de pagamento: '))

    #Quantidade de tiquetes 
    print()
    quantidade = int(input('Quantidade: '))

    #Demonstra o valor a ser pago, chamando a função valor_a_pagar()
    total_a_pagar = valor_a_pagar(user, quantidade)
    print()
    print('o valor a ser pago é: R$', total_a_pagar)

    #Armazena as informações no tipo estruturado '''Registro'''
    informacoes_venda = RegistroVenda(user, pay, quantidade, total_a_pagar)
    
    #Executa a função foi_pago()
    foi_pago(informacoes_venda, Historico)

    #Executa a função retornar()
    retornar_menu(Historico)



def valor_a_pagar(user: int, quantidade: int) -> int:
    '''
    Recebe *user* e *quantidade* e trabalha com ambos os dados para
    calcular a quantidade que deve ser cobrado, sendo que caso *user* seja igual à
    'ALUNO' ou igual à 'SERVIDOR_MEN_IGUAL_3' o total a ser cobrado
    será *quantidade* multiplicado por 5, caso *user* seja igual à 'SERVIDOR_MAIOR_3'
    ou à 'DOCENTE' o total a ser cobrado será *quantidade* multiplicado por 10, e caso
    *user* seja igual à 'EXTERNO', o total será *quantidade* vezes 19, retornando um numero inteiro
    
    Exemplos
    
    >>> valor_a_pagar(1,20)
    100
    >>> valor_a_pagar(2, 20)
    100
    >>> valor_a_pagar(3, 3)
    30
    >>> valor_a_pagar(4, 3)
    30
    >>> valor_a_pagar(5,10)
    190
    '''
    total = 0
    if user == RelacaoUniversidade.ALUNO.value or user == RelacaoUniversidade.SERVIDOR_MEN_IGUAL_3.value:
        total = quantidade*5
    elif user == RelacaoUniversidade.SERVIDOR_MAIOR_3.value or user == RelacaoUniversidade.DOCENTE.value:
        total = quantidade*10
    elif user == RelacaoUniversidade.EXTERNO.value:
        total = quantidade*19
    return total



def foi_pago(informacoes_venda: RegistroVenda, Historico: [RegistroVenda]):
    '''
    Questiona se foi pago, caso tenha sido pago, é registrado a venda na lista Historico,
    caso não tenha sido pago, não é registrado a venda.
    '''
    
    pago: str = input('Foi pago?')
       
    if pago.upper() == 'SIM' or pago.upper() == 'S':
        Historico.append(informacoes_venda)

    elif pago.upper() == 'NAO' or pago.upper() == 'NÃO' or pago.upper() == 'N':
        print ('Não foi efetuado o pagamento')      




def retornar_menu(Historico: [RegistroVenda]):
    '''
    Retorna para o menu ou reinicia a função registro_venda().
    '''
    print('---------------------------------------------')
    retornar: int = input('(1) para retornar ao menu: ')

    if retornar == '1':
        print('---------------------------------------------')
        menu(Historico)
        
    else:
        print('---------------------------------------------')
        registro_venda(Historico)



'''

MENU

'''



def menu(Historico: [RegistroVenda]):
    '''
    Menu inicial, em que caso *1* seja colocado como entrada,
    a função registro_venda() é executada, caso *2* seja fornecido e a lista Historico
    tiver elementos, a função relatorio() é executada, caso a lista Historico não tenha
    elementos é chamado a função menu(); caso *3* seja fornecido, o software para de
    ser executado, e caso seja inserido qualquer outro digito, é chamado a função menu() 
    '''
    print()
    print('=====| RU TÍQUETE |=====')
    print()
    print ('(1) Registro de venda') , print ('(2) Relatório') ,  print ('(3) Sair')
    
    inicio = int(input('Insira: '))
    
 
    if inicio == 1:
        print('---------------------------------------------')
        registro_venda(Historico)
    elif inicio == 2 and Historico == []:
        print('---------------------------------------------')
        print('Registre uma venda, para abrir o relatório')
        print('---------------------------------------------')
        menu(Historico)
    elif inicio == 2:
        print('---------------------------------------------')
        relatorio(Historico)
    elif inicio != 3:
        menu(Historico)
 
    


def main():
    '''
    Executa todo o código, chamando a função menu() e armazenando
    a lista Historico
    '''
    Historico : list[RegistroVenda] = []
    menu(Historico)  



main()









   
