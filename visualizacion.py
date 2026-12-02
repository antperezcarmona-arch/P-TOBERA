import numpy as np 
import matplotlib.pyplot as plt
def mostrar_resumen(datos_garganta, mach_salida, condiciones_salida, gasto_masico, datos_rendimiento):
    T_critica = datos_garganta["T_critica"]
    P_critica = datos_garganta["P_critica"]
    T_salida = condiciones_salida["T_salida"]
    P_salida = condiciones_salida["P_salida"]
    V_salida = condiciones_salida["V_salida"]
    A_salida = datos_rendimiento["A_salida"]
    empuje = datos_rendimiento["empuje"]
    Isp = datos_rendimiento["Isp"]
    V_caracteristica = datos_rendimiento["V_caracteristica"]
    Coef_empuje = datos_rendimiento["Coef_empuje"]
    print("\n" + "=" * 50)
    print("      INFORME DE SIMULACIÓN DE MOTOR COHETE")
    print("=" * 50)

    print("\n--- CONDICIONES CRÍTICAS EN LA GARGANTA ---")
    print(f"Temperatura crítica (T*):      {T_critica:.2f} K")
    print(f"Presión crítica (P*):          {P_critica:.2f} Pa")

    print("\n--- CONDICIONES DE FLUJO EN LA SALIDA ---")
    print(f"Número de Mach de salida (Me): {mach_salida:.3f}")
    print(f"Temperatura de salida (Te):    {T_salida:.2f} K")
    print(f"Presión de salida (Pe):        {P_salida:.2f} Pa")
    print(f"Velocidad de salida (Ve):      {V_salida:.2f} m/s")

    print("\n--- PRESTACIONES Y RENDIMIENTO DEL MOTOR ---")
    print(f"Área de salida (Ae):           {A_salida:.5f} m²")
    print(f"Gasto másico (ṁ):              {gasto_masico:.3f} kg/s")
    print(f"Empuje total (F):              {empuje:.2f} N")
    print(f"Impulso específico (Isp):      {Isp:.2f} s")
    print(f"Velocidad característica (c*): {V_caracteristica:.2f} m/s")
    print(f"Coeficiente de empuje (Cf):    {Coef_empuje:.3f}")
    
    print("\n" + "=" * 50 + "\n")

def graficar_flujo(datos_gas, datos_camara, datos_geometria_tobera):
    gamma = datos_gas["gamma"]
    P0 = datos_camara["P0"]
    T0 = datos_camara["T0"]
    relacion_max = datos_geometria_tobera["relacion_expansion"]
    exponente = (gamma + 1) / (2 * (gamma - 1))

    areas = np.linspace(1.0, relacion_max, 100)
    lista_mach = []
    lista_presion = []
    lista_temperatura = []

    for area in areas:
        if area == 1.0:
            mach = 1.0
        else:
            m_min, m_max = 1.0, 50.0
            while True:
                mach = (m_min + m_max) / 2
                area_calc = (1 / mach) * ((2 / (gamma + 1)) * (1 + ((gamma - 1) / 2) * mach**2))**exponente
                error = area_calc - area
                if abs(error) < 1e-6:
                    break
                elif error > 0:
                    m_max = mach
                else:
                    m_min = mach

        T_local = T0 / (1 + ((gamma - 1) / 2) * mach**2)
        P_local = P0 / (1 + ((gamma - 1) / 2) * mach**2)**(gamma / (gamma - 1))

        lista_mach.append(mach)
        lista_presion.append(P_local / 1000.0)
        lista_temperatura.append(T_local)

    fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(8, 9), sharex=True)
    fig.suptitle("Evolución del Flujo Isentrópico en la Tobera (Sección Divergente)", fontsize=13, fontweight="bold")

    ax1.plot(areas, lista_mach, color="tab:blue", linewidth=2)
    ax1.set_ylabel("Número de Mach")
    ax1.grid(True, linestyle="--", alpha=0.6)

    ax2.plot(areas, lista_presion, color="tab:red", linewidth=2)
    ax2.set_ylabel("Presión (kPa)")
    ax2.grid(True, linestyle="--", alpha=0.6)

    ax3.plot(areas, lista_temperatura, color="tab:orange", linewidth=2)
    ax3.set_ylabel("Temperatura (K)")
    ax3.set_xlabel("Relación de Áreas (A / A*)")
    ax3.grid(True, linestyle="--", alpha=0.6)

    plt.tight_layout()
    plt.show()