#Module whose objetctive is use the given data to calculate diferent aspect of the inner part of the engine
def calcular_condiciones_garganta(datos_gas, datos_camara):
    gamma = datos_gas["gamma"] #We take gamma, P0  and T0 values from the dictionaries 
    P0 = datos_camara["P0"]
    T0 = datos_camara["T0"]
    T_critica = T0 * (2/(gamma + 1))
    P_critica = P0 * (2/(gamma + 1))**(gamma / (gamma - 1))
    datos_garganta = {"T_critica": T_critica,
                      "P_critica": P_critica}
    return datos_garganta
def calcular_mach_salida(datos_geometria_tobera, datos_gas):
    relacion_expansion = datos_geometria_tobera["relacion_expansion"]
    gamma = datos_gas["gamma"]
    mach_max = 15
    mach_min = 1
    while True:
        mach_medio = ((mach_max + mach_min) / 2)
        relacion_calculada = (1/mach_medio) * ((2/(gamma + 1)) * (1 + ((gamma - 1)/2) * mach_medio**2))**((gamma + 1)/(2*(gamma - 1)))
        error = relacion_calculada - relacion_expansion
        if abs(error) > 0.00000001 and error > 0:
            mach_max = mach_medio
        if abs(error) > 0.00000001 and error < 0:
            mach_min = mach_medio
        if abs(error) < 0.00000001:
            break
    mach_salida = mach_medio
    return mach_salida
def calcular_condiciones_salida(datos_gas, datos_camara, mach_salida):
    gamma = datos_gas["gamma"]
    R = datos_gas["R"]
    P0 = datos_camara["P0"]
    T0 = datos_camara["T0"]
    T_salida = T0 / (1 + ((gamma - 1) / 2)*mach_salida**2)
    P_salida = P0 / (1 + ((gamma - 1) / 2)*mach_salida**2)**(gamma / (gamma - 1))
    V_salida = mach_salida*(gamma*R*T_salida)**0.5
    condiciones_salida = {
        "T_salida": T_salida,
        "P_salida": P_salida,
        "V_salida": V_salida
    }
    return condiciones_salida
