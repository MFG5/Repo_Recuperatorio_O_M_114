def cargar_datos (lista:list) -> list:
    '''
    Recibe: una lista vacia al ejecutarse
    Devuelve: la misma lista con sus valores alterados
    '''
    limite = len(lista)
    conteo = 0

    for i in range (limite):
        if conteo != limite:
            valor = int(input("Ingrese un valor a la carga: "))
            while valor <= 0 or type(valor) != int:
                valor = int(input("Ingrese un valor valido: "))
            lista[i] = valor
            conteo += 1
        elif conteo == limite:
            print("Se ha completado la carga de datos")

    print(lista)
    return lista

def calcular_impacto(lista: list, porcentaje: int) -> None:
    '''
    Recibe: la lista con todos sus valores
    Devuelve: el porcentaje pedido a calcular
    '''

    impacto_buscado = []
    for i in range (len(lista)):
        dato_base = (lista[i]) * porcentaje
        valor_en_lista = dato_base / len(lista)
        impacto_buscado.append(dato_base)
    
    return impacto_buscado
