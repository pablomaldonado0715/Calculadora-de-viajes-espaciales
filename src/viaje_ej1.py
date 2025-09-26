distancia_km = 384400  # distancia Tierra - Luna
velocidad_kmh = 5000
tiempo_horas = distancia_km // velocidad_kmh
tiempo_dias = tiempo_horas // 24
semanas = tiempo_dias // 7  
resto_dias = tiempo_dias % 7 
print(f"Tardarías {semanas} semanas y {resto_dias} días en llegar.")

