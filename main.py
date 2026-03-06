#Tela Inicial

print("BEM-VINDO A LOJA DO SEU ZÉ")


sair_do_sistema = False

    #Entrada de Dados
while not sair_do_sistema:
    print ("Crie um Pedido de Compra:") 
    input_pedido_compra = input("Pedido: ")
    pedido = input_pedido_compra

    print (f"Insira o Produto para o Pedido {input_pedido_compra}:")
    input_pedido_produto = input("Produto: ")
    produto = input_pedido_produto

    print ("Insira a Quantidade:")
    input_pedido_quantidade = input("quantidade: ")
    quantidade = int(input_pedido_quantidade)
    

    #Processamento de Dados "Validações"

    if quantidade <= 0:
        print("Quantidade inválida")    

    if pedido and produto and quantidade:
        print("Pedido feito!")

    #Saida de Dados


    sair_input = input("Digite [sair] para sair: ")
    if sair_input == "sair":
        sair_do_sistema = True
