def tabuada(n, limite=10):
    for i in range(1, limite + 1):
        print(f"{n} x {i} = {n * i}")


# Programa principal
print("Tabuada até 10:")
tabuada(5)

print("\nTabuada até 5:")
tabuada(5, 5)