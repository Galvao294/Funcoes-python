def eh_primo(n):

    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

print("Números primos entre 1 e 50:")
for numero in range(1, 51):
    if eh_primo(numero):
        print(numero)