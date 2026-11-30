# ==========================================================
# PROJETO A3 - SISTEMA ACADÊMICO
# PESSOA 1 (Maria) - Cadastros e estrutura do sistema
# Cursos, Professores, Disciplinas e Alunos
# ==========================================================

class Curso:
    def __init__(self, id, nome, semestres):
        self.__id = id
        self.__nome = nome
        self.__semestres = semestres

    def get_id(self):
        return self.__id

    def get_nome(self):
        return self.__nome

    def get_semestres(self):
        return self.__semestres

    def exibir(self):
        print(self.__id, "-", self.__nome, "|", self.__semestres, "semestres")

class Professor:
    def __init__(self, id, nome, email):
        self.__id = id
        self.__nome = nome
        self.__email = email

    def get_id(self):
        return self.__id

    def get_nome(self):
        return self.__nome

    def get_email(self):
        return self.__email

    def exibir(self):
        print(self.__id, "-", self.__nome, "|", self.__email)

class Disciplina:
    def __init__(self, id, nome, carga_horaria, curso, professor):
        self.__id = id
        self.__nome = nome
        self.__carga_horaria = carga_horaria
        self.__curso = curso
        self.__professor = professor

    def get_id(self):
        return self.__id

    def get_nome(self):
        return self.__nome

    def get_carga_horaria(self):
        return self.__carga_horaria

    def get_curso(self):
        return self.__curso

    def get_professor(self):
        return self.__professor

    def exibir(self):
        print(self.__id, "-", self.__nome, "|", self.__carga_horaria, "h |",
              self.__curso.get_nome(), "| Prof.", self.__professor.get_nome())

class Aluno:
    def __init__(self, matricula, nome, idade, curso):
        self.__matricula = matricula
        self.__nome = nome
        self.__idade = idade
        self.__curso = curso

    def get_matricula(self):
        return self.__matricula

    def get_nome(self):
        return self.__nome

    def get_idade(self):
        return self.__idade

    def get_curso(self):
        return self.__curso

    def exibir(self):
        print(self.__matricula, "-", self.__nome, "|", self.__idade,
              "anos |", self.__curso.get_nome())

cursos = []
disciplinas = []
professores = []
alunos = []

def ler_texto(mensagem):
    """Pede um texto e só aceita se não estiver vazio."""
    while True:
        texto = input(mensagem).strip()
        if texto != "":
            return texto
        print("Erro: este campo não pode ficar vazio.")

def ler_inteiro(mensagem, minimo, maximo):
    """Pede um número inteiro dentro de um intervalo."""
    while True:
        valor = input(mensagem).strip()
        if valor.isdigit():
            numero = int(valor)
            if numero >= minimo and numero <= maximo:
                return numero
            print("Erro: digite um número entre", minimo, "e", maximo)
        else:
            print("Erro: digite apenas números.")

def escolher_item(lista, titulo):
    """Mostra uma lista numerada de objetos e devolve o escolhido."""
    print("\n" + titulo)
    for i in range(len(lista)):
        print(i + 1, "-", lista[i].get_nome())
    escolha = ler_inteiro("Escolha o número: ", 1, len(lista))
    return lista[escolha - 1]

def nome_ja_existe(lista, nome):
    """Verifica se já existe um objeto com esse nome na lista."""
    for item in lista:
        if item.get_nome().lower() == nome.lower():
            return True
    return False

def listar(lista, titulo, mensagem_vazia):
    """Lista qualquer lista chamando o método exibir() de cada objeto."""
    print("\n=== " + titulo + " ===")
    if len(lista) == 0:
        print(mensagem_vazia)
    else:
        for i in range(len(lista)):
            lista[i].exibir()

def cadastrar_curso():
    print("\n=== CADASTRO DE CURSO ===")
    nome = ler_texto("Nome do curso: ")

    if nome_ja_existe(cursos, nome):
        print("Esse curso já está cadastrado!")
        return

    semestres = ler_inteiro("Duração em semestres (1 a 12): ", 1, 12)

    curso = Curso(len(cursos) + 1, nome, semestres)
    cursos.append(curso)
    print("Curso cadastrado com sucesso! Código:", curso.get_id())

def cadastrar_professor():
    print("\n=== CADASTRO DE PROFESSOR ===")
    nome = ler_texto("Nome do professor: ")

    if nome_ja_existe(professores, nome):
        print("Esse professor já está cadastrado!")
        return

    email = ler_texto("E-mail do professor: ")
    while "@" not in email:
        print("E-mail inválido (precisa ter @).")
        email = ler_texto("E-mail do professor: ")

    professor = Professor(len(professores) + 1, nome, email)
    professores.append(professor)
    print("Professor cadastrado com sucesso! Código:", professor.get_id())

def cadastrar_disciplina():
    print("\n=== CADASTRO DE DISCIPLINA ===")

    if len(cursos) == 0:
        print("Cadastre um curso primeiro!")
        return
    if len(professores) == 0:
        print("Cadastre um professor primeiro!")
        return

    nome = ler_texto("Nome da disciplina: ")
    carga = ler_inteiro("Carga horária (20 a 200 horas): ", 20, 200)
    curso = escolher_item(cursos, "Escolha o curso da disciplina:")

    for d in disciplinas:
        if d.get_nome().lower() == nome.lower() and d.get_curso() == curso:
            print("Essa disciplina já existe nesse curso!")
            return

    professor = escolher_item(professores, "Escolha o professor responsável:")

    disciplina = Disciplina(len(disciplinas) + 1, nome, carga, curso, professor)
    disciplinas.append(disciplina)
    print("Disciplina cadastrada com sucesso! Código:", disciplina.get_id())

def cadastrar_aluno():
    print("\n=== CADASTRO DE ALUNO ===")

    if len(cursos) == 0:
        print("Cadastre um curso primeiro!")
        return

    nome = ler_texto("Nome do aluno: ")
    idade = ler_inteiro("Idade (14 a 100): ", 14, 100)
    curso = escolher_item(cursos, "Escolha o curso do aluno:")

    matricula = 1000 + len(alunos) + 1
    aluno = Aluno(matricula, nome, idade, curso)
    alunos.append(aluno)
    print("Aluno cadastrado com sucesso! Matrícula:", aluno.get_matricula())