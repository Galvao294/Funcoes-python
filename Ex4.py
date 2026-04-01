produtos = [
    {'nome': 'Caderno', 'preco': 12.50, 'estoque': 30},
    {'nome': 'Caneta',  'preco': 2.00,  'estoque': 150},
]

por_preco = sorted(produtos, key=lambda p: p['preco'])

print("Ordem crescente de preço:")
for p in por_preco:
    print(p)

    por_estoque = sorted(produtos, key=lambda p: p['estoque'], reverse=True)

    print("\nOrdem decrescente de estoque:")
    for p in por_estoque:
        print(p)