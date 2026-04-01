def calcular_imc(peso, altura):

    imc = peso / (altura ** 2)
    return imc

def classificar_imc(imc):

    if imc < 18.5:
        return "Baixo peso (Magreza)"
    elif imc < 25:
        return "Peso normal (Adequado)"
    elif imc < 30:
        return "Sobrepeso (Pré-obesidade)"
    elif imc < 35:
        return "Obesidade grau I"
    elif imc < 40:
        return "Obesidade grau II"
    else:
        return "Obesidade grau III (Mórbida/Grave)"

peso = float(input("Peso (kg): "))
altura = float(input("Altura (m): "))

imc = calcular_imc(peso, altura)

classificacao = classificar_imc(imc)

print(f"IMC: {imc:.2f}")
print(f"Classificação: {classificacao}")