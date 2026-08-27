print("¡Hola Automation Tester!")

#ACTIVIDAD 1 - CLASE 2
nombre = input("¿Cuál es tu nombre? ")
edad = int(input("¿Cuántos años tenés? "))
profesion = input("¿Cuál es tu profesión? ")
print(f"Hola, mi nombre es {nombre}, tengo {edad} años y soy {profesion}.")

#ACTIVIDAD 2 - CLASE 2
for numero in range(1, 21):
    if numero % 2 == 0:
        print(numero)

#ACTIVIDAD 1 - CLASE 3
  #Calculadora lineal
num1 = float(input("Primer número: "))
num2 = float(input("Segundo número: "))
oper = input("Operación (+, -, *, /): ")
if oper == '+':
 result = num1 + num2
elif oper == '-':
 result = num1 - num2
elif oper == '*':
 result = num1 * num2
elif oper == '/':
 result = num1 / num2
else:
 result = "Inválida"
print(f"Resultado: {result}")

  #Refactoreo de calculadora lineal
def sumar(num1, num2):
    return num1 + num2

def restar(num1, num2):
    return num1 - num2

def multiplicar(num1, num2):
    return num1 * num2

def dividir(num1, num2):
    if num2 == 0:
        raise ZeroDivisionError("No se puede dividir por cero")
    return num1 / num2

try:
    num1 = float(input("Primer número: "))
    num2 = float(input("Segundo número: "))
    oper = input("Operación (+, -, *, /): ")

    if oper == "+":
        result = sumar(num1, num2)
    elif oper == "-":
        result = restar(num1, num2)
    elif oper == "*":
        result = multiplicar(num1, num2)
    elif oper == "/":
        result = dividir(num1, num2)
    else:
        raise ValueError("Operación inválida")

    print(f"Resultado: {result}")

except ValueError as error:
    print(f"Error: {error}")

except ZeroDivisionError as error:
    print(f"Error: {error}") 
