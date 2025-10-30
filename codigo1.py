def invertir_array(array):
    return array[::-1]

n = int(input("Cantidad de elementos: "))
array_original = []

for i in range(n):
    elemento = input(f"Elemento {i+1}: ")
    array_original.append(elemento)

array_invertido = invertir_array(array_original)

print(f"Original: {array_original}")
print(f"Invertido: {array_invertido}")