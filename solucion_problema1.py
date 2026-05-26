# ============================================================
#  Fundamentos de Programación – Fase 5 Evaluación Final POA
#  Problema 1: Nivel de Compromiso de Sesiones de Clientes
#  Curso: 213022
# ============================================================

# --- Datos Iniciales: Matriz de sesiones ---
# Formato: [ID Cliente, Duración (segundos), Eventos Clics]
sesiones = [
    ["C001", 210, 12],
    ["C002", 45,  2],
    ["C003", 130, 6],
    ["C004", 200, 3],
    ["C005", 55,  9],
    ["C006", 300, 15],
    ["C007", 80,  1],
]

# --- Módulo: función que clasifica el compromiso de una sesión ---
def clasificar_compromiso(duracion, clics):
    """
    Clasifica el nivel de compromiso de una sesión web.

    Parámetros:
        duracion (int): Duración de la sesión en segundos.
        clics    (int): Número de eventos clic registrados.

    Retorna:
        str: "Alto", "Bajo" o "Medio"
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


# --- Salida: informe de clasificación por cliente ---
def generar_informe(matriz):
    """Recorre la matriz y muestra el informe de compromiso."""
    print("=" * 45)
    print("   INFORME DE NIVEL DE COMPROMISO DE SESIONES")
    print("=" * 45)
    print(f"{'ID Cliente':<12} {'Duración (s)':<14} {'Clics':<8} {'Nivel'}")
    print("-" * 45)

    for fila in matriz:
        id_cliente = fila[0]
        duracion   = fila[1]
        clics      = fila[2]
        nivel      = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<12} {duracion:<14} {clics:<8} {nivel}")

    print("=" * 45)


# --- Punto de entrada del programa ---
if __name__ == "__main__":
    generar_informe(sesiones)
