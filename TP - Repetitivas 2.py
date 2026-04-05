#Act. 1 _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ .

#nombre recopilado
nombre = input("Ingrese nombre: ")
while not(nombre.isalpha()):
    nombre = input("Nombre de usuario invalido, no ingrese números: ")
    if not(nombre.isalpha()):
        continue

#productos a comprar
cantidad = input("Cantidad de productos: ")
t = False
while not(t):
    if (isinstance(cantidad, int)):
        cantidad = input("Solo números enteros, ingrese otro: ")
        continue
    elif not(cantidad.isdigit()):
        cantidad = input("Cantidad invalida, ingrese una cantidad númerica positiva: ")
        continue
    else:
        t = True

#datos hasta ahora
print()
print(f"Usuario: {nombre.title()}")
print(f"Productos: {cantidad}")

#dividir productos
productos_con_descuento = 0
suma = 0
cantidad = int(cantidad)
for i in range(cantidad):
    precio = input("\nIngrese el precio del producto: ")

    while not precio.isdigit():
        precio = input("Precio invalido, prueve de nuevo: ")

    precio = float(precio)
    d = False
    while not d:
        descuento = input("¿Se aplica tasidescuento? (N/s): ").lower()
        if descuento == "n":
            design = "n"
            d = True
        elif descuento == "s":
            design = "s"
            productos_con_descuento = (precio * 0.1) + productos_con_descuento
            d = True
        else:
            d = False 
    suma = suma + precio
    c = i+1
    print(f"Producto {c} - Precio: {precio} Descuento (S/N): {design}")

print("\n/-------LISTA-------/")
print(f"Cliente: {nombre}")
print(f"Total sin descuento: ${suma:.2f}")
print(f"Total con descuentos: ${(suma - productos_con_descuento):.2f}")
print(f"Ahorro: ${productos_con_descuento:.2f}")
print(f"Promedio por producto: ${((suma - productos_con_descuento)/cantidad):.2f}")

#Act. 2 _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ .

usuario_correcto = "alumno"
clave_correcta = "python123"
intentos_maximos = 3
intento = 1
acceso = True

#menu de ingreso
while intento <= intentos_maximos:
    print(f"Intento {intento}/{intentos_maximos} - Usuario:", end=" ")
    usuario = input()
    print("Clave:", end=" ")
    clave = input()

    if usuario == usuario_correcto and clave == clave_correcta:
        print("Acceso concedido.")
        acceso = False
        intento = 4
    else:
        print("Error: credenciales inválidas.")
        intento += 1

if acceso:
    print("Cuenta bloqueada.")
else:
    #menu
    opcion_4 = False
    while not opcion_4:
        print("\n1) Estado  2) Cambiar clave  3) Mensaje  4) Salir")
        opcion = input("Opción: ")

        if not opcion.isdigit():
            print("Error: ingrese un número válido.")
            continue

        opcion = int(opcion)

        if opcion < 1 or opcion > 4:
            print("Error: opción fuera de rango.")
            continue

#opciones
        if opcion == 1:
            print("Estado de inscripción: Inscripto")

        elif opcion == 2:
            nueva_clave = input("Nueva clave: ")

            if len(nueva_clave) < 6:
                print("Error: mínimo 6 caracteres.")
                continue

            confirmacion = input("Confirmar clave: ")

            if nueva_clave != confirmacion:
                print("Error: las claves no coinciden.")
            else:
                clave_correcta = nueva_clave
                print("Clave actualizada correctamente.")

        elif opcion == 3:
            print("¡Seguí adelante, estás aprendiendo mucho cada día!")

        elif opcion == 4:
            print("Saliendo del sistema...")
            opcion_4 = True

#Act. 3 _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ .

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

#nombre
o = False
while not(o):
    operador = input("Ingrese nombre del operador: ")
    if operador.isalpha():
        o = True
    else:
        print("Error: solo letras.")

#menu de inicio
opcion5 = False
while not opcion5:
    print("\n1)-Reservar turno  2)-Cancelar turno  3)-Ver agenda del día  4)-Ver resumen general  5)-Cerrar sistema")
    
    opcion = input("Opción: ")
    if not opcion.isdigit():
        print("Error: ingrese un número válido.")
        continue

    opcion = int(opcion)
    if opcion < 1 or opcion > 5:
        print("Error: opción fuera de rango.")
        continue

#reservar turno
    if opcion == 1:
        dia = input("Elegir día (1=Lunes, 2=Martes): ")

        if not dia.isdigit() or int(dia) not in (1, 2):
            print("Error: día inválido.")
            continue

        paciente = input("Nombre del paciente: ")

        if not paciente.isalpha():
            print("Error: solo letras.")
            continue

        #lunes
        if int(dia) == 1:
            if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4:
                print("Error: paciente ya tiene turno ese día.")
            elif lunes1 == "":
                lunes1 = paciente
                print("Turno asignado en Lunes - Turno 1")
            elif lunes2 == "":
                lunes2 = paciente
                print("Turno asignado en Lunes - Turno 2")
            elif lunes3 == "":
                lunes3 = paciente
                print("Turno asignado en Lunes - Turno 3")
            elif lunes4 == "":
                lunes4 = paciente
                print("Turno asignado en Lunes - Turno 4")
            else:
                print("No hay turnos disponibles el lunes.")

        #martes
        elif int(dia) == 2:
            if paciente == martes1 or paciente == martes2 or paciente == martes3:
                print("Error: paciente ya tiene turno ese día.")
            elif martes1 == "":
                martes1 = paciente
                print("Turno asignado en Martes - Turno 1")
            elif martes2 == "":
                martes2 = paciente
                print("Turno asignado en Martes - Turno 2")
            elif martes3 == "":
                martes3 = paciente
                print("Turno asignado en Martes - Turno 3")
            else:
                print("No hay turnos disponibles el martes.")

#cancelar turno
    elif opcion == 2:
        dia = input("Elegir día (1=Lunes, 2=Martes): ")

        if not dia.isdigit() or int(dia) not in (1, 2):
            print("Error: día inválido.")
            continue

        paciente = input("Nombre del paciente: ")

        if not paciente.isalpha():
            print("Error: solo letras.")
            continue

        encontrado = False

        if int(dia) == 1:
            if lunes1 == paciente:
                lunes1 = ""
                encontrado = True
            elif lunes2 == paciente:
                lunes2 = ""
                encontrado = True
            elif lunes3 == paciente:
                lunes3 = ""
                encontrado = True
            elif lunes4 == paciente:
                lunes4 = ""
                encontrado = True

        elif int(dia) == 2:
            if martes1 == paciente:
                martes1 = ""
                encontrado = True
            elif martes2 == paciente:
                martes2 = ""
                encontrado = True
            elif martes3 == paciente:
                martes3 = ""
                encontrado = True

        if encontrado:
            print("Turno cancelado.")
        else:
            print("Paciente no encontrado.")

#agenda de turnos
    elif opcion == 3:
        dia = input("Elegir día (1=Lunes, 2=Martes): ")

        if not dia.isdigit() or int(dia) not in (1, 2):
            print("Error: día inválido.")
            continue

        if int(dia) == 1:
            print("Lunes:")
            print("Turno 1:", lunes1 if lunes1 != "" else "(libre)")
            print("Turno 2:", lunes2 if lunes2 != "" else "(libre)")
            print("Turno 3:", lunes3 if lunes3 != "" else "(libre)")
            print("Turno 4:", lunes4 if lunes4 != "" else "(libre)")

        elif int(dia) == 2:
            print("Martes:")
            print("Turno 1:", martes1 if martes1 != "" else "(libre)")
            print("Turno 2:", martes2 if martes2 != "" else "(libre)")
            print("Turno 3:", martes3 if martes3 != "" else "(libre)")


    elif opcion == 4:
        ocupados_lunes = 0
        ocupados_martes = 0

        if lunes1 != "": ocupados_lunes += 1
        if lunes2 != "": ocupados_lunes += 1
        if lunes3 != "": ocupados_lunes += 1
        if lunes4 != "": ocupados_lunes += 1

        if martes1 != "": ocupados_martes += 1
        if martes2 != "": ocupados_martes += 1
        if martes3 != "": ocupados_martes += 1

        print("Lunes -> Ocupados:", ocupados_lunes, "| Disponibles:", 4 - ocupados_lunes)
        print("Martes -> Ocupados:", ocupados_martes, "| Disponibles:", 3 - ocupados_martes)

        if ocupados_lunes > ocupados_martes:
            print("Día con más turnos: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Día con más turnos: Martes")
        else:
            print("Empate en cantidad de turnos.")

#salir
    elif opcion == 5:
        print("Sistema cerrado.")
        opcion5 = True

#Act. 4 _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ .

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
bloqueo_alarma = False
racha_forzar = 0
intentos = 0

#nombre
nombre = input("Ingrese nombre del agente: ")
while not nombre.isalpha():
    nombre = input("Error. Ingrese solo letras: ")

print(f"\nBienvenido agente {nombre.title()}.\n")

#inicio
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:

#bloqueo por alarma
    if alarma and tiempo <= 3:
        print("\n ¡Sistema bloqueado por alarma!")
        bloqueo_alarma = True

#estado de juego
    print("\nMWMWMW====---(  ESTADO  )---====WMWMWM")
    print(f"\nEnergía: {energia}")
    print(f"Tiempo: {tiempo}")
    
    print(f"Cerraduras abiertas: {cerraduras_abiertas}")
    print(f"Alarma: {'ON' if alarma else 'OFF'}")
    print(f"Código parcial: {codigo_parcial}")
    
#menú
    print("\n1. --- Forzar cerradura (-20 energía, -2 tiempo)")
    if not bloqueo_alarma:
        print("2. --- Hackear panel (-10 energía, -3 tiempo)")
    else:
        print("MWMWM/ --- / Deshabilitada por alarma")
    print("3. --- Descansar (+15 energía, -1 tiempo)")
    
    opcion = input("\n/===000===/ Elegí una opción: ")
    while not opcion.isdigit() or int(opcion) not in [1, 2, 3]:
        opcion = input("¡Error!. Elegí 1, 2 o 3: ")
    
    opcion = int(opcion)

#forzar
    if opcion == 1:
        energia -= 20
        tiempo -= 2
        racha_forzar += 1

#sistema anti-forzado
        if racha_forzar == 3:
            print("\n ¡Forzaste demasiado seguido! *La cerradura se trabó*")
            alarma = True
            continue

#baja energía
        if energia < 40:
            num = input(" ¡Riesgo de alarma! Elegí un número (1-3): ")
            while not num.isdigit() or int(num) not in [1, 2, 3]:
                num = input("Error. Elegí un número entre 1 y 3: ")
            
            if int(num) == 3:
                print("\n ¡Se activó la alarma!")
                alarma = True
                continue

        if not alarma:
            cerraduras_abiertas += 1
            print("\n ***Cerradura abierta***")

#hackeo
    elif opcion == 2 and not bloqueo_alarma:
        energia -= 10
        tiempo -= 3
        racha_forzar = 0
        intentos += 1

#sistema anti-hackeo
        if  intentos == 3:
            print("\n ¡Se detectaron demaciados intentos! *Sistema de hackeo bloqueado*")
            alarma = True
            continue

        print("\n// Hackeando...")
        for i in range(4):
            print(f"Progreso {i+1}/4")
            codigo_parcial += "A"

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("\n ¡Hackeo exitoso! *Se abrió una cerradura*")

#descansar
    elif opcion == 3:
        tiempo -= 1
        racha_forzar = 0

        energia += 15
        if energia > 100:
            energia = 100

        if alarma:
            energia -= 10
            print("\n ¡La alarma afecta el descanso! (-10 energía extra)")

        print("\n *Descansaste* Zzz....")

#resultado final
if cerraduras_abiertas == 3:
    print("\n ¡VICTORIA! ¡Abriste la bóveda con éxito!")
elif energia <= 0 or tiempo <= 0:
    print("\n ¡Te quedaste sin recursos! ¡DERROTA!")

#Act. 5 _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ .

print("     ▓▒░ «- - GLADIADOR - - » ░▒▓")

#nombre
print("\n# ¡Preparate para la lucha! #")
nombre = input("¿Cual es tu nombre Gladiador?: ")
while not nombre.isalpha():
    print(" # ¿Ese es tú nombre? # ¡Elije uno que demuestre lo preparado que estas para la lucha!")
    nombre = input("Nombrate como un verdadero Gladiador, los números y los espacios no se permiten: ")

nombre = nombre.title()
vida_jugador = 100
vida_enemigo = 100
pociones = 3
daño_pesado = 15
daño_enemigo = 12
turno_jugador = True

print("\n  .#│█│ « INICIO DEL COMBATE » │█│#.")

while vida_jugador > 0 and vida_enemigo > 0:

    print(f"\n{nombre} (HP: {vida_jugador}) vs Enemigo (HP: {vida_enemigo})  /:» Pociones: ({pociones}) «:/")
    
#movimiento del gladiador
    print("¿Cuál sera tú próximo movimiento? Elije saviamente: ")
    print("1. Ataque Pesado")
    print("2. Ráfaga Veloz")
    print("3. Curar")

#elección
    opcion = input("Opción: ")

    while not opcion.isdigit() or int(opcion) not in [1, 2, 3]:
        print("Elije uno de los movimientos disponibles.")
        opcion = input("Opción: ")

    opcion = int(opcion)

#1
    if opcion == 1:
        if vida_enemigo < 20:
            daño = daño_pesado * 1.5
            print("\n¡Golpe Crítico!")
        else:
            daño = daño_pesado

        vida_enemigo -= daño
        print(f"\n¡Atacaste a tu enemigo y le has hecho {daño} puntos de daño!")

#2
    elif opcion == 2:
        print("\n ¡Inicias una ráfaga de puñetazos!")
        for i in range(3):
            vida_enemigo -= 5
            print("\n El golpe le ha hecho 5 de daño")

#3
    elif opcion == 3:
        if pociones > 0:
            vida_jugador += 30
            pociones -= 1
            print("\n ¡Te curaste 30 puntos de vida!")
        else:
            print("\n ¡No quedan pociones!")

#enemigo
    if vida_enemigo > 0:
        vida_jugador -= daño_enemigo
        print(f"\n/// ¡El Enemigo arremete contra ti y te hace {daño_enemigo} puntos de daño! ///")
    
    if vida_enemigo > 0 and vida_jugador > 0: 
        print("\n  .#(█│-« NUEVO TURNO »-│█)#.")

#finales
if vida_jugador > 0:
    print(f"\n¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("\n¡DERROTA! Has caído en combate.")