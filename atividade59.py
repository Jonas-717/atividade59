# Centímetros, milímetros e quilômetros.
# Mostre todos os resultados formatados.
# Exemplo: 1.5m → 150cm | 1500mm | 0.0015km.

medida = float(input("Digite um valor em Metros : "))

print(f"{medida}m -> {medida*10}cm -> {medida*100}mm -> {medida/1000}km")