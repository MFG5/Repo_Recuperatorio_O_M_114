from Modulos._init_ import *

avistamientos = [25] * 8
menu = True
comprobacion = False
mensaje = """Cargue los valores de la primera opción.
            Volviendo al menu.
            """

while menu == True:
    print("""
    =================
    Menu de Monitoreo
    =================
    1_ Cargar Avistamientos
    =================
    Impacto Bioambiental
    =================
    2_ Zonas con menos del 8 por ciento
    3_ Zonas con menos del 12 por ciento
    4_ Zonas con menos del 18 por ciento
    =================
    5_ Salir
    =================
    """)
    opcion = int(input("Seleccione una opción: "))

    if avistamientos == 0:
        comprobacion = False
    else:
        comprobacion = True

    match opcion:
        case 1:
            cargar_datos(avistamientos)
        case 2:
            if comprobacion == False:
                print(mensaje)
            else:
                calcular_impacto(avistamientos, 8)
        case 3:
            if comprobacion == False:
                print(mensaje)
            else:
                calcular_impacto(avistamientos, 12)
        case 4:
            if comprobacion == False:
                print(mensaje)
            else:
                calcular_impacto(avistamientos, 18)
        case 5:
            print("Terminando la ejecución del programa: ")
            menu = False
