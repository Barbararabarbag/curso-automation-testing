# print("¡Hola Automation Tester!")

# # CLASE 2 - ACTIVIDAD 1
# nombre = input("¿Cuál es tu nombre? ")
# edad = int(input("¿Cuántos años tenés? "))
# profesion = input("¿Cuál es tu profesión? ")
# print(f"Hola, mi nombre es {nombre}, tengo {edad} años y soy {profesion}.")

# # CLASE 2 - ACTIVIDAD 2
# for numero in range(1, 21):
#     if numero % 2 == 0:
#         print(numero)

# # CLASE 3 - ACTIVIDAD 1
#   #Calculadora lineal
# num1 = float(input("Primer número: "))
# num2 = float(input("Segundo número: "))
# oper = input("Operación (+, -, *, /): ")
# if oper == '+':
#  result = num1 + num2
# elif oper == '-':
#  result = num1 - num2
# elif oper == '*':
#  result = num1 * num2
# elif oper == '/':
#  result = num1 / num2
# else:
#  result = "Inválida"
# print(f"Resultado: {result}")

#   #Refactoreo de calculadora lineal
# def sumar(num1, num2):
#     return num1 + num2

# def restar(num1, num2):
#     return num1 - num2

# def multiplicar(num1, num2):
#     return num1 * num2

# def dividir(num1, num2):
#     if num2 == 0:
#         raise ZeroDivisionError("No se puede dividir por cero")
#     return num1 / num2

# try:
#     num1 = float(input("Primer número: "))
#     num2 = float(input("Segundo número: "))
#     oper = input("Operación (+, -, *, /): ")

#     if oper == "+":
#         result = sumar(num1, num2)
#     elif oper == "-":
#         result = restar(num1, num2)
#     elif oper == "*":
#         result = multiplicar(num1, num2)
#     elif oper == "/":
#         result = dividir(num1, num2)
#     else:
#         raise ValueError("Operación inválida")

#     print(f"Resultado: {result}")

# except ValueError as error:
#     print(f"Error: {error}")

# except ZeroDivisionError as error:
#     print(f"Error: {error}") 

# CLASE 4 - ACTIVIDAD 1 y 2
# FUNCIONES DE LA CALCULADORA

def sumar(num1, num2):
    return num1 + num2


def restar(num1, num2):
    return num1 - num2


def multiplicar(num1, num2):
    return num1 * num2


def dividir(num1, num2):
    if num2 == 0:
        raise ValueError("No se puede dividir por cero")
    return num1 / num2

import pytest


@pytest.fixture
def numeros_enteros():
    return 10, 5


@pytest.fixture
def numeros_flotantes():
    return 0.1, 0.2

# TESTS DE SUMAR

@pytest.mark.smoke
@pytest.mark.parametrize("num1, num2, esperado", [
    (10, 5, 15),
    (20, 10, 30),
    (3, 7, 10)
])
def test_sumar_exito(num1, num2, esperado):
    assert sumar(num1, num2) == esperado

def test_sumar_flotantes(numeros_flotantes):
    num1, num2 = numeros_flotantes
    assert sumar(num1, num2) == pytest.approx(0.3)    


# TESTS DE RESTAR

@pytest.mark.parametrize("num1, num2, esperado", [
    (10, 5, 5),
    (20, 10, 10),
    (7, 3, 4)
])
def test_restar_exito(num1, num2, esperado):
    assert restar(num1, num2) == esperado


def test_restar_error():
    with pytest.raises(TypeError):
        restar("10", 5)


# TESTS DE MULTIPLICAR

def test_multiplicar_exito(numeros_enteros):
    num1, num2 = numeros_enteros
    assert multiplicar(num1, num2) == 50


def test_multiplicar_error():
    with pytest.raises(TypeError):
        multiplicar("10", "5")


# TESTS DE DIVIDIR

def test_dividir_exito(numeros_enteros):
    num1, num2 = numeros_enteros
    assert dividir(num1, num2) == 2


@pytest.mark.exception
def test_dividir_error():
    with pytest.raises(ValueError):
        dividir(10, 0)        