# ==========================================================
# PROJETO A3 - SISTEMA ACADÊMICO
# PESSOA 3 - Certificado, relatórios e integração
# Conclusão do curso (mínimo de 10 aprovações), certificado,
# menu principal e integração dos módulos.
#
# EXECUTE ESTE ARQUIVO:  python pessoa3_certificado.py
# ==========================================================
from datetime import date

from pessoa1_cadastros import (
    cursos, disciplinas, professores, alunos,
    ler_inteiro, escolher_item, listar,
    cadastrar_curso, cadastrar_professor,
    cadastrar_disciplina, cadastrar_aluno,
)
from pessoa2_notas import (
    notas, contar_aprovacoes, registrar_nota, boletim_aluno,
)

APROVACOES_MINIMAS = 10

def emitir_certificado():
    print("\n=== EMITIR CERTIFICADO ===")

    if len(alunos) == 0:
        print("Nenhum aluno cadastrado.")
        return

    aluno = escolher_item(alunos, "Escolha o aluno:")
    aprovacoes = contar_aprovacoes(aluno)

    if aprovacoes < APROVACOES_MINIMAS:
        print("\nCertificado não emitido.")
        print("Aluno:", aluno.get_nome())
        print("Disciplinas aprovadas:", aprovacoes,
              "de", APROVACOES_MINIMAS, "necessárias.")
        print("Faltam", APROVACOES_MINIMAS - aprovacoes, "aprovação(ões).")
        return

    data_emissao = date.today().strftime("%d/%m/%Y")

    print("\n==================================================")
    print("               CERTIFICADO DE CONCLUSÃO")
    print("==================================================")
    print("Certificamos que o(a) aluno(a)")
    print("   ", aluno.get_nome().upper())
    print("concluiu com êxito o curso de")
    print("   ", aluno.get_curso().get_nome())
    print("com", aprovacoes, "disciplinas aprovadas.")
    print("\nData de emissão:", data_emissao)
    print("==================================================")

def menu():
    while True:
        print("\n==============================")
        print("   SISTEMA ACADÊMICO - A3")
        print("==============================")
        print("1 - Cadastrar curso")
        print("2 - Cadastrar professor")
        print("3 - Cadastrar disciplina")
        print("4 - Cadastrar aluno")
        print("5 - Listar cursos")
        print("6 - Listar disciplinas")
        print("7 - Listar professores")
        print("8 - Listar alunos")
        print("9 - Registrar notas")
        print("10 - Boletim do aluno")
        print("11 - Listar todas as notas")
        print("12 - Emitir certificado")
        print("0 - Sair")

        opcao = ler_inteiro("Escolha uma opção: ", 0, 12)

        if opcao == 1:
            cadastrar_curso()
        elif opcao == 2:
            cadastrar_professor()
        elif opcao == 3:
            cadastrar_disciplina()
        elif opcao == 4:
            cadastrar_aluno()
        elif opcao == 5:
            listar(cursos, "CURSOS CADASTRADOS", "Nenhum curso cadastrado.")
        elif opcao == 6:
            listar(disciplinas, "DISCIPLINAS CADASTRADAS", "Nenhuma disciplina cadastrada.")
        elif opcao == 7:
            listar(professores, "PROFESSORES CADASTRADOS", "Nenhum professor cadastrado.")
        elif opcao == 8:
            listar(alunos, "ALUNOS CADASTRADOS", "Nenhum aluno cadastrado.")
        elif opcao == 9:
            registrar_nota()
        elif opcao == 10:
            boletim_aluno()
        elif opcao == 11:
            listar(notas, "NOTAS REGISTRADAS", "Nenhuma nota registrada.")
        elif opcao == 12:
            emitir_certificado()
        else:
            print("Encerrando o sistema. Até logo!")
            break

if __name__ == "__main__":
    menu()