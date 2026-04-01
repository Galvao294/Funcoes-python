class Aluno:
    def __init__(self, nome):
        self.nome = nome
        self.notas = []

    def adicionar_nota(self, nota):
        if 0 <= nota <= 10:
            self.notas.append(nota)
        else:
            print("Nota inválida. Digite um valor entre 0 e 10.")

    def calcular_media(self):
        if len(self.notas) == 0:
            return 0
        return sum(self.notas) / len(self.notas)

    def situacao(self):
        media = self.calcular_media()
        if media >= 6.0:
            return "Aprovado"
        elif media >= 4.0:
            return "Recuperação"
        else:
            return "Reprovado"


# Criando uma turma com 3 alunos
aluno1 = Aluno("João")
aluno2 = Aluno("Maria")
aluno3 = Aluno("Pedro")

# Adicionando notas
aluno1.adicionar_nota(7)
aluno1.adicionar_nota(8)

aluno2.adicionar_nota(5)
aluno2.adicionar_nota(4)

aluno3.adicionar_nota(3)
aluno3.adicionar_nota(2)

# Lista da turma
turma = [aluno1, aluno2, aluno3]

# Exibindo relatório final
print("=== RELATÓRIO FINAL ===")
for aluno in turma:
    print(f"\nAluno: {aluno.nome}")
    print(f"Notas: {aluno.notas}")
    print(f"Média: {aluno.calcular_media():.2f}")
    print(f"Situação: {aluno.situacao()}")