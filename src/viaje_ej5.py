while True: 
   distancia_km = int(input("Dime la distancia en km: "))
   velocidad_kmh = int(input("Dime la velocidad en km/h: "))
   tiempo_horas = distancia_km // velocidad_kmh
   tiempo_dias = tiempo_horas // 24
   dias = 16
   semanas = dias // 7   # semanas completas
   resto_dias = dias % 7 # días sobrantes
   semana_dias = semanas + resto_dias
   print(f"{semanas} semanas y {resto_dias} días")

   otra = input("¿Quieres hacer otra simulación? (s/n): ").lower()
   if otra != "s":
     break