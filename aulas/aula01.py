# Aula 01 - Variáveis
# Linnhas com # são comentários: o Python ignora 
codigo = "CAD04"
nome = "Cadeira Tiffany Acrilico Transparente"
estoque = 870
preco = 12.00
print(nome)
print(f"{codigo} - {nome}: {estoque} unidades a R$ {preco:.2f}")
# Item 2 - Dior
codigo = "CAD79"
nome = "Cadeira Dior Acrilico Cristal"
estoque = 300
preco = 12.00
print(f"{codigo} - {nome}: {estoque} unidades a R$ {preco:.2f}")
# Etapa 2 - Contas com um pedido
codigo = "CAD04"
estoque = 870
reservado = 800
pedido = 100

disponivel = estoque - reservado
total = pedido * preco

print(f"{codigo}: disponíveis {disponivel} unidades")
print(f"Total do pedido: R$ {total:.2f}")
# Etapa 3 - Decisão
if pedido > disponivel: 
    print("Indisponível nas datas!")
else:
    print("Pode confirmar o pedido.")
    restante = disponivel - pedido
    print(f"Restante do pedido: {restante} unidades")