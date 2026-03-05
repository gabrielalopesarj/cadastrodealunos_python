alunos = {    "Ana": 8.5,
    "Carlos": 6.0,
    "João": 4.5,
    "Marina": 9.0
}

def loopdanota(notasdoaluno):
        if notasdoaluno[-1] == -1:
            del notasdoaluno[-1]
            return notasdoaluno
        else:  
            notasdoaluno.append(pedir_nota(f"Digite a nota de {nomedoaluno} ou -1 para finalizar:"))
            return loopdanota(notasdoaluno)

def situacaodoaluno(media_np):
    if media_np >= 7:
        print(f"O aluno foi aprovado. Sua média foi {media_np}.")
    elif 5 <= media_np < 7:
        print(f"O Aluno está de recuperação. Sua média foi {media_np}.")
    else:  
        print(f"O Aluno foi reprovado. Sua média foi {media_np}.")

def pedir_nota(mensagem):
    while True:
        try:
            nota = int(input(mensagem))
            if nota < -1 or nota > 10:
                print("Nota inválida. Digite entre 0 e 10 ou -1 para sair.")
                continue
            else: 
                return nota
        except ValueError:
            print("Digite apenas números válidos.")

def cadastronovo():
    while True:
        try:
            b =str(input("Deseja cadastrar um novo aluno?"))
            if b == "Sim":
                notasdoaluno.clear() 
                return b
            elif b == "Não":
                print("Obrigada pelo seu tempo.")
                return b
            else: print("Digite apenas Sim ou Não. Vamos tentar novamente.")
        except ValueError:
            print("Digite apenas Sim ou Não. Vamos tentar denovo.")
        

while True:
    nomedoaluno = input("Digite o nome do Aluno: ")
    notasdoaluno = []

    notasdoaluno.append(pedir_nota(f"Digite a nota 1 de {nomedoaluno}:" ))
    notasdoaluno.append(pedir_nota(f"Digite a nota 2 de {nomedoaluno}:" ))
    notasdoaluno.append(pedir_nota(f"Digite a nota 3 de {nomedoaluno}:" ))
    loopdanota(notasdoaluno)

    import numpy as np 
    media_np = round(float(np.mean(notasdoaluno)))
    alunos[nomedoaluno] = media_np

    situacaodoaluno(media_np)
  
    b = cadastronovo()
  
    if b == "Não":
       break

def menu1():
    quantidade = len(alunos)
    print(f"\nA quantidade de alunos cadastrados na turma é {quantidade}. Obrigada pela consulta.\n")

def menu2():
    mediadaturma = sum(alunos.values()) / len(alunos)
    print(f"\nA média da turma é {mediadaturma}. Obrigada pela consulta.\n")

def menu3():
    aprovados = len({nomedoaluno: media_np for nomedoaluno, media_np in alunos.items() if media_np >= 7})
    print(f"\nA quantidade de alunos aprovados é {aprovados}.\n")

def menu4():
    reprovados = len({nomedoaluno: media_np for nomedoaluno, media_np in alunos.items() if media_np < 6})
    print(f"\nA quantidade de alunos reprovados é {reprovados}.\n")

def fmenu():
    while True:
        try: 
            menu = int(input("Digite um número para escolher no MENU." \
            " 1 - Quantidade de Alunos Cadastrados." \
            " 2 - Média da turma." \
            " 3 - Quantidade de alunos aprovados." \
            " 4 - Quantidade de alunos reprovados." \
            " 5 - Finalizar consulta."))
            if menu < 1 or menu > 5:
                print("Digite apenas de 1 a 5.")
                continue
            else:
                return menu
        except ValueError:
            print("Digite apenas números válidos.")

while True:
    menu = fmenu()

    if menu == 1:
        menu1()
    elif menu == 2:
        menu2()
    elif menu == 3:
        menu3()      
    elif menu == 4:
        menu4() 
    else:
        print("Consulta finalizada.")
        break