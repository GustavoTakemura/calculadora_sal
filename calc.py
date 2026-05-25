print("-"*20)

print("calculadora")
print("-"*20)
print("\n")
numero1=int(input("digite o primeiro numero \n"))
numero2=int(input ("digite o segundo numero \n"))
escolha=int(input("escolha sua operação: \n 1. adição \n 2. subtração \n 3. multipĺicação \n 4. divisão \n"))

if escolha == 1:
    resultado= numero1 + numero2
    print(f"resultado {resultado}")
elif escolha == 2:
    resultado= numero1 - numero2
    print(f"resultado {resultado}")
elif escolha == 3:
    resultado= numero1 * numero2
    print(f"resultado {resultado}")
elif escolha == 4:
    resultado= numero1 / numero2
    print(f"resultado {resultado}")
else:
    print("opção invalida")
