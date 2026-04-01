class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def aplicar_desconto(self, percentual):
        self.preco -= self.preco * (percentual / 100)

    def __str__(self):
        return f"{self.nome} - R${self.preco:.2f}"


# (a) Cadastrar pelo menos 3 produtos
produtos = [
    Produto("Notebook", 3500),
    Produto("Mouse", 80),
    Produto("Monitor", 900),
    Produto("Teclado", 150)
]


# (b) Exibir todos os produtos
print("=== PRODUTOS CADASTRADOS ===")
for p in produtos:
    print(p)


# (c) Aplicar desconto para produtos acima de R$100
for p in produtos:
    if p.preco > 100:
        p.aplicar_desconto(10)  # 10% de desconto


print("\n=== PRODUTOS COM DESCONTO ===")
for p in produtos:
    print(p)


# (d) Encontrar o mais barato e o mais caro
mais_barato = min(produtos, key=lambda p: p.preco)
mais_caro = max(produtos, key=lambda p: p.preco)


print("\n=== PRODUTO MAIS BARATO ===")
print(mais_barato)

print("\n=== PRODUTO MAIS CARO ===")
print(mais_caro)