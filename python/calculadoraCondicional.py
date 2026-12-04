print("=======================================")
print("         MI CALCULADORA")
print("=======================================")

while True:
    print("")
    print("¿Qué operación deseas realizar?")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicación")
    print("4. División")
    print("5. Potencia")
    print("6. Radicación")
    print("7. Salir")
    print("-------------------------------")

    opción = input("Elige una opción: ")

    if opción == "1":
       num1 = input("Ingresa el primer número: ")
       num1 = int(num1)
       num2 = input("Ingrese el segundo número: ")
       num2 = int(num2)
       print("El resultado de la suma es:", num1 + num2)
    elif opción == "2":
        num1 = input("Ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("")   