item = []
compras = []
total_gasto = 0
print('-=' * 30)
print('GERENCIADOR DE COMPRAS'.center(60))
print('-=' * 30)
orcamento = float(input('Qual é seu orçamento? R$'))
print('-=' * 20)
while True:
    nome = str(input('Nome: '))
    qtd = int(input('Quantidade: '))
    preco = float(input('Preço R$'))
    item.append(nome)
    item.append(qtd)
    item.append(preco)
    total_gasto += qtd *  preco
    compras.append(item[:])
    item.clear()
    resposta = ' '
    while resposta not in 'SN':
        resposta = str(input('Quer continuar? [S/N]: ')).strip().upper()
    if resposta == 'N':
        break
    print('-=' * 20)
print('-=' * 20)
print('RESULTADO DA COMPRA'.center(40))
print('-=' * 20)
print(f'{"NOME:":<15} {"PREÇO:":<10} {"QUANTIDADE:":>5}')
for p in compras:
    print(f'{p[0]:<15} R$ {p[2]:<7.2f} {p[1]:>5}')
print()
print('-=' * 20)
print('TOTAL DA COMPRA'.center(40))
print(f'R${total_gasto:.2f}'.center(40))
print('-=' * 20)
if total_gasto > orcamento:
    print(f'⚠️ Atenção! Você ultrapassou o orçamento em R$ {total_gasto - orcamento:.2f}')
else:
    print(f'✅ Dentro do orçamento! Sobraram R$ {orcamento - total_gasto:.2f}.')
