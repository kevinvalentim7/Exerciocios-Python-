nome= input ("qual o seu nome?\n")
salario = float(input ("qual é seu salario?\n"))



print(nome)
print(salario)

if(salario > 3500):
    novoSalario = salario * 1.10
    print('parbéns agora seu salário é' + format(novoSalario))
elif(salario <= 3500):
    novoSalario = salario * 1.12
    print('parabéns agora seu salário é' + format(novoSalario))

