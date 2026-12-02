#Módulo cuyo objetivo es el calcular dieferentes valores con el objetivo de determinar el rendimiento de nuestro motor cohete
def calcular_gasto_masico(datos_gas, datos_camara, datos_geometria_tobera):
    gamma = datos_gas["gamma"]
    R = datos_gas["R"]
    P0 = datos_camara["P0"]
    T0 = datos_camara["T0"]
    A_garganta = datos_geometria_tobera["A_garganta"]
    gasto_masico = ((P0 * A_garganta) / ((R * T0)**0.5)) * (gamma * ((2 / (gamma + 1))**((gamma + 1) / (gamma - 1))))**0.5
    return gasto_masico
def calcular_prestaciones(datos_camara, datos_geometria_tobera, condiciones_salida, gasto_masico):
    P_ambiente = 101325.0
    go = 9.80665
    P0 = datos_camara["P0"]
    A_garganta = datos_geometria_tobera["A_garganta"]
    relacion_expansion = datos_geometria_tobera["relacion_expansion"]
    P_salida = condiciones_salida["P_salida"]
    V_salida = condiciones_salida["V_salida"]
    A_salida = A_garganta * relacion_expansion
    empuje = (gasto_masico*V_salida) + (P_salida - P_ambiente)*A_salida
    Isp = empuje/(gasto_masico*go)
    V_caracteristica = (P0 * A_garganta) / gasto_masico
    Coef_empuje = empuje / (P0*A_garganta)
    datos_rendimiento = {
        "A_salida": A_salida,
        "empuje": empuje,
        "Isp": Isp,
        "V_caracteristica": V_caracteristica,
        "Coef_empuje": Coef_empuje
    }
    return datos_rendimiento