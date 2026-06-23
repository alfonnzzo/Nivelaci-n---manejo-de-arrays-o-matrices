personas = []

while True:
    print("\n--- CARGA DE DATOS ---")
    nombre = input("Ingrese el nombre (o 'fin' para terminar): ")

    if nombre.lower() == "fin":
        break

    edad = int(input("Ingrese la edad: "))
    nota = float(input("Ingrese la nota: "))

    personas.append([nombre, edad, nota])

print("\n=== LISTA ORIGINAL ===")
for persona in personas:
    print(f"Nombre: {persona[0]} | Edad: {persona[1]} | Nota: {persona[2]}")

ordenadas = sorted(personas, key=lambda x: x[2], reverse=True)

print("\n=== LISTA ORDENADA POR NOTA ===")
for persona in ordenadas:
    print(f"Nombre: {persona[0]} | Edad: {persona[1]} | Nota: {persona[2]}")

suma = 0
for persona in personas:
    suma += persona[2]

if len(personas) > 0:
    promedio = suma / len(personas)
    print(f"\nPromedio general de notas: {promedio:.2f}")
else:
    print("\nNo se ingresaron datos.")