distancia_marte_km = 225000000  # distancia Tierra - Marte
for velocidad_kmh in range(10000,60000,10000):
    tiempo_horas = distancia_marte_km // velocidad_kmh
    tiempo_dias = tiempo_horas // 24
    tiempo_semanas = tiempo_dias // 7
    tiempo_dias = tiempo_dias % 7
    print(f"Tiempo: {tiempo_semanas} semanas y {tiempo_dias} días a {velocidad_kmh} km/h")
