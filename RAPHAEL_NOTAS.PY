# ==========================================================
# PROJETO A3 - SISTEMA ACADÊMICO
# PESSOA 2 - Notas, médias e aprovação
# Registrar notas, relacionar aluno + disciplina + nota,
# calcular média e verificar a situação do aluno
# ==========================================================
from pessoa1_cadastros import alunos, disciplinas, escolher_item

MEDIA_MINIMA = 7.0
class Nota:
    def __init__(self, aluno, disciplina, nota1, nota2):
        self.__aluno = aluno
        self.__disciplina = disciplina
        self.__nota1 = nota1
        self.__nota2 = nota2

    def get_aluno(self):
        return self.__aluno

    def get_disciplina(self):
        return self.__disciplina

    def get_nota1(self):
        return self.__nota1

    def get_nota2(self):
        return self.__nota2

    def calcular_media(self):
        return (self.__nota1 + self.__nota2) / 2

    def get_situacao(self):
        if self.calcular_media() >= MEDIA_MINIMA:
            return "Aprovado"
        return "Reprovado"

    def esta_aprovado(self):
        return self.get_situacao() == "Aprovado"

    def exibir(self):
        print(self.__aluno.get_nome(), "|", self.__disciplina.get_nome(),
              "| N1:", self.__nota1, "| N2:", self.__nota2,
              "| Média: %.2f" % self.calcular_media(),
              "|", self.get_situacao())

notas = []
def ler_nota(mensagem):
    """Pede uma nota entre 0 e 10 (aceita vírgula ou ponto)."""
    while True:
        valor = input(mensagem).strip().replace(",", ".")
        try:
            numero = float(valor)
        except ValueError:
            print("Erro: digite um número (ex.: 7.5).")
            continue
        if numero >= 0 and numero <= 10:
            return numero
        print("Erro: a nota deve ficar entre 0 e 10.")
def buscar_nota(aluno, disciplina):
    """Procura a nota de um aluno em uma disciplina (None se não houver)."""
    for n in notas:
        if (n.get_aluno().get_matricula() == aluno.get_matricula()
                and n.get_disciplina().get_id() == disciplina.get_id()):
            return n
    return None
def notas_do_aluno(aluno):
    """Devolve todas as notas de um aluno."""
    resultado = []
    for n in notas:
        if n.get_aluno().get_matricula() == aluno.get_matricula():
            resultado.append(n)
    return resultado
def contar_aprovacoes(aluno):
    """Conta em quantas disciplinas o aluno foi aprovado."""
    total = 0
    for n in notas_do_aluno(aluno):
        if n.esta_aprovado():
            total += 1
    return total
def registrar_nota():
    print("\n=== REGISTRAR NOTAS ===")

    if len(alunos) == 0:
        print("Cadastre um aluno primeiro!")
        return
    if len(disciplinas) == 0:
        print("Cadastre uma disciplina primeiro!")
        return
    aluno = escolher_item(alunos, "Escolha o aluno:")

    disciplinas_do_curso = []
    for d in disciplinas:
        if d.get_curso().get_id() == aluno.get_curso().get_id():
            disciplinas_do_curso.append(d)

    if len(disciplinas_do_curso) == 0:
        print("Não há disciplinas cadastradas para o curso",
              aluno.get_curso().get_nome())
        return

    disciplina = escolher_item(disciplinas_do_curso, "Escolha a disciplina:")
    if buscar_nota(aluno, disciplina) is not None:
        print("Este aluno já tem nota registrada nessa disciplina!")
        return
    nota1 = ler_nota("Nota 1 (0 a 10): ")
    nota2 = ler_nota("Nota 2 (0 a 10): ")
    registro = Nota(aluno, disciplina, nota1, nota2)
    notas.append(registro)
    print("Notas registradas! Média: %.2f - %s"
          % (registro.calcular_media(), registro.get_situacao()))

def boletim_aluno():
    print("\n=== BOLETIM DO ALUNO ===")

    if len(alunos) == 0:
        print("Nenhum aluno cadastrado.")
        return
    aluno = escolher_item(alunos, "Escolha o aluno:")
    notas_aluno = notas_do_aluno(aluno)
    print("\nAluno:", aluno.get_nome(), "| Curso:", aluno.get_curso().get_nome())
    if len(notas_aluno) == 0:
        print("Esse aluno ainda não tem notas registradas.")
        return

    soma = 0
    for n in notas_aluno:
        n.exibir()
        soma += n.calcular_media()
    print("\nDisciplinas cursadas:", len(notas_aluno))
    print("Disciplinas aprovadas:", contar_aprovacoes(aluno))
    print("Média geral: %.2f" % (soma / len(notas_aluno)))