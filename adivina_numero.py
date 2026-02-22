import random
# Crea un programa que adivine un numero

print("¡Bienvenido al juego de adivina el número!")
print("He pensado en un número entre 1 y 100.")

numero_secreto = random.randint(1, 100)
intentos = 0

while True:

    entrada = input("¿Cuál crees que es?: ")

    try:
        numero_usuario = int(entrada)
        intentos = intentos + 1

        if numero_usuario > 100:
            print("No puedes ingresar numeros mayores a 100")
        elif numero_usuario < numero_secreto:
            print("Mas alto")
        elif numero_usuario > numero_secreto:
            print("Más bajo")
        elif numero_usuario == numero_secreto:
            print(f"¡Ganaste en {intentos} intentos!")
            break

    except ValueError:
        print("Error: Por favor, escribe un número válido.")

# mejorado

# try:
#         numero_usuario = int(entrada)

#         # Validamos PRIMERO el rango (agregué también los menores a 1)
#         if numero_usuario < 1 or numero_usuario > 100:
#             print("El número debe estar entre 1 y 100.")
#             continue

#         # Si pasa la validación, AHORA SÍ cobramos el intento
#         intentos = intentos + 1

#         if numero_usuario < numero_secreto:
#             print("Más alto")
#         elif numero_usuario > numero_secreto:
#             print("Más bajo")
#         else:  # Ya no hace falta "elif == ...", es la única opción que queda
#             print(f"¡Ganaste en {intentos} intentos!")
#             break

#     except ValueError:
#         print("Error: Por favor, escribe un número válido.")
