class Turma:
    def __init__(self, turma, alunos, notas):
        self.turma = turma
        self.alunos = alunos
        self.notas = notas

    def media_turma(self):
        if len(self.notas) == 0:
            return 0
        return sum(self.notas) / len(self.notas)

    def melhor_aluno(self):
        if len(self.notas) == 0:
            return None

        melhor_indice = 0
        for i in range(1, len(self.notas)):
            if self.notas[i] > self.notas[melhor_indice]:
                melhor_indice = i

        return self.alunos[melhor_indice]

    def exibir_turma(self):
        print(f"Turma: {self.turma}")
        for i in range(len(self.alunos)):
            print(f"   {self.alunos[i]} - Nota: {self.notas[i]:.1f}")


turma = Turma(
    "3A",
    ["Ana", "Bruno", "Caio"],
    [8.5, 9.0, 7.5]
)

turma.exibir_turma()
print(f"Média da turma: {turma.media_turma():.1f}")
print(f"Melhor aluno: {turma.melhor_aluno()}")
