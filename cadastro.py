

nome = input ("Digite o seu nome: ")
idade = input ("Digite a sua idade': ")
curso = input ("Digite o seu curso: ")
n1 = float(input ("Digite a sua primeira nota: "))
n2 = float(input ("Digite a sua segunda nota: "))
media = (n1 + n2) /2
print ("Média: ", media)
if (media >= 6.0):
    status = "aprovado"
elif (media >= 5.0):
    status = "em recuperação"
else:
    status = "reprovado"

print ("O aluno", nome, "tem", idade, "anos, realiza o curso de", curso, "possui a média", media, "e foi", status)
git add