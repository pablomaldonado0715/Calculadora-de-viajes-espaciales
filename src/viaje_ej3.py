edad = int(input("Dime tu edad: "))
nivel_fisico = 0
while(nivel_fisico < 1 or nivel_fisico > 10):
    nivel_fisico = int(input("Dime tu nivel físico (1-10): "))

if edad < 18:
    print("Debes ser mayor de edad.")
elif nivel_fisico < 5:
    print("Debes estar en mejor forma.")
else:
    print("¡Listo para despegar!")

