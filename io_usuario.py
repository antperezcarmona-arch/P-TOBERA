#User interface for data introduction and validation 
def obtener_propiedades_gas():
    while True:   
        try:
            R = float(input("Inserte la constante específica del gas (R): "))
            if R <= 0:
                raise ValueError
            break
        except ValueError:
            print("ERROR: El valor de de la constante específica del gas debe ser mayor que cero")
    while True:
        try:
            gamma = float(input("Inserte el valor del coeficiente de expansión isentrópica (gamma): "))
            if gamma <= 1:
                raise ValueError
            break
        except ValueError:
            print("ERROR: El valor del coeficiente de expansión isentrópico debe ser mayor que 1")
    datos_gas = {
        "R": R,
        "gamma": gamma
    }
    return datos_gas

def obtener_condiciones_cámara(): 
    while True:
        try:
            P0 = float(input("Inserte la presión de la cámara de combustión (pascales): "))
            if P0 > 0:
                break
            raise ValueError
        except ValueError:
            print("ERROR: El valor de la presión debe ser mayor que cero")
    while True:
        try:
            T0 = float(input("Inserte la temperatura de la cámara de combustión (kelvin): "))
            if T0 > 0:
                break
            raise ValueError
        except ValueError:
            print("ERROR: El valor de la temperatura debe ser mayor que cero")
    datos_cámara = {
        "P0": P0,
        "T0": T0
    }
    return datos_cámara

def obtener_geometría_tobera():
    while True:
        try:
            A_garganta = float(input("Inserte el área de la garganta (punto más estrecho) de la tobera (en metros cuadrados): "))
            if A_garganta > 0:
                break
            raise ValueError
        except ValueError:
            print("ERROR: El valor del área de la garganta debe ser mayor que cero")
    while True:
        try:
            relacion_expansion = float(input("Inserte el valor de la relación entre el área de salida y el área de la garganta (debe ser un nñumero mayor a 1) "))
            if relacion_expansion > 1:
                break
            raise ValueError
        except ValueError:
            print("ERROR: La relación entre el área de salida y el área de la garganta debe ser mayor que 1")
    datos_geometria_tobera = {
        "A_garganta": A_garganta,
        "relacion_expansion": relacion_expansion
    }
    return datos_geometria_tobera
