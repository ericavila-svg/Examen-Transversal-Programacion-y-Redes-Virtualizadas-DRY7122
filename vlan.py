while True:

    vlan = input("Ingrese número de VLAN (s para salir): ")

    if vlan.lower() == "s":
        print("Programa finalizado.")
        break

    if not vlan.isdigit():
        print("Debe ingresar un número válido.\n")
        continue

    vlan = int(vlan)

    if 1 <= vlan <= 1005:
        print(f"La VLAN {vlan} pertenece al rango NORMAL.\n")

    elif 1006 <= vlan <= 4094:
        print(f"La VLAN {vlan} pertenece al rango EXTENDIDO.\n")

    else:
        print("Número de VLAN fuera del rango permitido.\n")

