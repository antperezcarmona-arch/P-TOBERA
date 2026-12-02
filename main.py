import io_usuario
import thermodynamics
import rendimiento
import visualizacion

def ejecutar_simulacion():
    # 1. Entrada de datos (Módulo 1)
    # Aquí llamamos a las funciones que creaste en io_usuario.py
    datos_gas = io_usuario.obtener_propiedades_gas()
    datos_camara = io_usuario.obtener_condiciones_cámara()
    datos_geometria_tobera = io_usuario.obtener_geometría_tobera()
    
    # 2. Cálculos termodinámicos (Módulo 2)
    datos_garganta = thermodynamics.calcular_condiciones_garganta(datos_gas, datos_camara)
    mach_salida = thermodynamics.calcular_mach_salida(datos_geometria_tobera, datos_gas)
    condiciones_salida = thermodynamics.calcular_condiciones_salida(datos_gas, datos_camara, mach_salida)

    # 3. Cálculos de rendimiento (Módulo 3)
    gasto_masico = rendimiento.calcular_gasto_masico(datos_gas, datos_camara, datos_geometria_tobera)
    datos_rendimiento = rendimiento.calcular_prestaciones(datos_camara, datos_geometria_tobera, condiciones_salida, gasto_masico)

    # 4. Visualización de resultados y gráficas (Módulo 4)
    visualizacion.mostrar_resumen(datos_garganta, mach_salida, condiciones_salida, gasto_masico, datos_rendimiento)
    visualizacion.graficar_flujo(datos_gas, datos_camara, datos_geometria_tobera)

if __name__ == "__main__":
    ejecutar_simulacion()