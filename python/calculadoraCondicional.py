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
        num2 = input("Ingresa el segundo número: ")
        num2 = int(num2) 
        print("El resultado de la resta es:", num1 - num2)

    elif opción == "3":
        num1 = input("Ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número: ")
        num2 = int(num2)
        print("El resultado de la multiplicación es:", num1 * num2)

    elif opción == "4":
        num1 = input("Ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número: ")
        num2 = int(num2)
        print("El resultado de la división es:", num1 / num2)

    elif opción == "5":
         num1 = input("Ingresa el primer número: ")
         num1 = int(num1)
         num2 = input("Ingresa el segundo número: ")
         num2 = int(num2)
         print("El resultado de la potencia es:", num1 ** num2)

    elif opción == "6":
         num1 = input("Ingresa el primer número: ")
         num1 = int(num1)
         num2 = input("Ingresa el segundo número: ")
         num2 = int(num2)
         print("El resultado de la radicación es:", num1 **(1/num2))

    elif opción == "7":
         print("¡Gracias por usar la calculadora!")
         break

    else:
        print("Opción incorrecta. Intenta nuevamente.")

print("================================")
print("        ¡HASTA PRONTO!")   
print("================================")

