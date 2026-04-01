class Retangulo:
    def __init__(self, largura, altura):
        self.largura = largura
        self.altura = altura

    def area(self):
        return self.largura * self.altura

    def perimetro(self):
        return 2 * (self.largura + self.altura)

    def eh_quadrado(self):
        return self.largura == self.altura


r1 = Retangulo(5, 3)
r2 = Retangulo(4, 4)

print("Retângulo 1:")
print(f"Largura: {r1.largura}")
print(f"Altura: {r1.altura}")
print(f"Área: {r1.area()}")
print(f"Perímetro: {r1.perimetro()}")
print(f"É quadrado? {r1.eh_quadrado()}")

print("\nRetângulo 2:")
print(f"Largura: {r2.largura}")
print(f"Altura: {r2.altura}")
print(f"Área: {r2.area()}")
print(f"Perímetro: {r2.perimetro()}")
print(f"É quadrado? {r2.eh_quadrado()}")