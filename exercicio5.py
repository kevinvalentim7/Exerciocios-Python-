impar = (1, 3, 5, 7, 9)
par = (2, 4, 6, 8)
neutro = (0,)

numeroColocado = float(input("Coloque aqui o número escolhido: \n"))

if numeroColocado in impar:
    print("O número é ímpar.")
elif numeroColocado in par:
    print("O número é par.")
elif numeroColocado in neutro: 
    print("O número é neutro.")
else:
    print("O número não está na lista.")
