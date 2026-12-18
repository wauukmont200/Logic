numero1 = float(input("Digite o primeiro número: "))
numero2 = float(input("Digite o segundo número: "))

print("Escolha a operação desejada:")
print("1 - Adição")
print("2 - Subtração")
print("3 - Multiplicação")
print("4 - Divisão")

operação= input("Digite o número da operação desejada:  ")

if operação == "1":
    resultado = numero1 + numero2
    print("O resultado da adição é:", {resultado})

elif operação == "2":
    resultado = numero1 - numero2
    print("O resultado da subtração é:", {resultado})

elif operação == "3":
    resultado = numero1 * numero2
    print("O resultado da multiplicação é:", {resultado})

elif operação == "4":
    resultado = numero1 / numero2
    print("O resultado da divisão é:", {resultado})

<<<<<<< HEAD
print ("Obrigado por usar a calculadora!")
=======
    print("Hello, World")
>>>>>>> 0dfa9b5 (atualizar todas as pastas)
