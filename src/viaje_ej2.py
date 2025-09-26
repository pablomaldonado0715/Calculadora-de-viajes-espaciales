distancia_km = int(input("Dime la distancia en km: "))
velocidad_kmh = int(input("Dime la velocidad en km/h: "))
tiempo_horas = distancia_km // velocidad_kmh
tiempo_dias = tiempo_horas // 24
semanas = tiempo_dias // 7  
resto_dias = tiempo_dias % 7 
print(f"Tardarías {semanas} semanas y {resto_dias} días en llegar.")

