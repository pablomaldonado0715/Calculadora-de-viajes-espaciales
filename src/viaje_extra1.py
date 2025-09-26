distancia_nave = int(input("Introdice la distancia total: "))
autonomia = 150000
paradas = 0
for km in range(autonomia,distancia_nave, autonomia):
    print(f"Parada en el km {km}")
    paradas += 1
print(f"Total de paradas para repostar: {paradas}")