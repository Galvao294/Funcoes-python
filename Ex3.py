def calculadora(operacao, *args):
    if not args:
        raise ValueError("Você deve fornecer pelo menos um número.")

    if operacao == 'soma':
        return sum(args)

    elif operacao == 'media':
        return sum(args) / len(args)

    elif operacao == 'maximo':
        return max(args)

    elif operacao == 'minimo':
        return min(args)

    else:
        raise ValueError("Operação inválida.")


def menu():
    while True:
        print("\n=== CALCULADORA ===")
        print("1 - Soma")
        print("2 - Média")
        print("3 - Máximo")
        print("4 - Mínimo")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == '0':
            print("Encerrando...")
            break

        operacoes = {
            '1': 'soma',
            '2': 'media',
            '3': 'maximo',
            '4': 'minimo'
        }

        if opcao not in operacoes:
            print("Opção inválida!")
            continue

        entrada = input("Digite os números separados por espaço: ")

        try:
            numeros = list(map(float, entrada.split()))
            resultado = calculadora(operacoes[opcao], *numeros)
            print(f"Resultado: {resultado}")
        except ValueError as e:
            print(f"Erro: {e}")


if __name__ == "__main__":
    menu()