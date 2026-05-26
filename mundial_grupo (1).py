"""
PARCIAL CORTE 3 - LÓGICA DE PROGRAMACIÓN
Gestión de resultados de un grupo del Mundial FIFA
Autor: MR
Fecha: 26/05/2026
"""

import pandas as pd

# ============================================================
#  DATOS DEL GRUPO
# ============================================================

equipos = {
    "Argentina": {"PJ": 0, "PG": 0, "PE": 0, "PP": 0, "GF": 0, "GC": 0, "Pts": 0},
    "Brasil":    {"PJ": 0, "PG": 0, "PE": 0, "PP": 0, "GF": 0, "GC": 0, "Pts": 0},
    "Colombia":  {"PJ": 0, "PG": 0, "PE": 0, "PP": 0, "GF": 0, "GC": 0, "Pts": 0},
    "Ecuador":   {"PJ": 0, "PG": 0, "PE": 0, "PP": 0, "GF": 0, "GC": 0, "Pts": 0},
}

partidos = []   # historial de partidos jugados

# ============================================================
#  DATOS PRECARGADOS (partidos del grupo)
# ============================================================

partidos_precargados = [
    ("Argentina", 3, "Ecuador",  0),
    ("Brasil",    2, "Colombia", 1),
    ("Argentina", 1, "Colombia", 1),
    ("Brasil",    0, "Ecuador",  1),
    ("Argentina", 2, "Brasil",   0),
    ("Colombia",  2, "Ecuador",  1),
]


# ============================================================
#  FUNCIONES AUXILIARES
# ============================================================

def actualizar_estadisticas(local, goles_local, visitante, goles_visitante):
    """Actualiza PJ, GF, GC, victorias, empates, derrotas y puntos."""
    equipos[local]["PJ"] += 1
    equipos[visitante]["PJ"] += 1
    equipos[local]["GF"] += goles_local
    equipos[local]["GC"] += goles_visitante
    equipos[visitante]["GF"] += goles_visitante
    equipos[visitante]["GC"] += goles_local

    if goles_local > goles_visitante:          # gana local
        equipos[local]["PG"] += 1
        equipos[local]["Pts"] += 3
        equipos[visitante]["PP"] += 1
    elif goles_local < goles_visitante:        # gana visitante
        equipos[visitante]["PG"] += 1
        equipos[visitante]["Pts"] += 3
        equipos[local]["PP"] += 1
    else:                                      # empate
        equipos[local]["PE"] += 1
        equipos[visitante]["PE"] += 1
        equipos[local]["Pts"] += 1
        equipos[visitante]["Pts"] += 1


def cargar_datos_iniciales():
    """Carga automáticamente los partidos precargados al iniciar el programa."""
    print("\n Cargando datos de partidos precargados...")
    for local, goles_local, visitante, goles_visitante in partidos_precargados:
        actualizar_estadisticas(local, goles_local, visitante, goles_visitante)
        partidos.append((local, goles_local, visitante, goles_visitante))
    print(f" Se cargaron {len(partidos_precargados)} partidos correctamente.")


def mostrar_tabla():
    """Muestra la tabla de posiciones usando pandas, ordenada por puntos y diferencia de goles."""
    filas = []
    for nombre, e in equipos.items():
        dg = e["GF"] - e["GC"]
        filas.append({
            "Equipo": nombre,
            "PJ": e["PJ"],
            "PG": e["PG"],
            "PE": e["PE"],
            "PP": e["PP"],
            "GF": e["GF"],
            "GC": e["GC"],
            "DG": dg,
            "Pts": e["Pts"],
        })

    df = pd.DataFrame(filas)
    df = df.sort_values(by=["Pts", "DG", "GF"], ascending=False).reset_index(drop=True)
    df.index += 1                      # posición desde 1
    df.index.name = "#"

    print("\n" + "="*70)
    print("                   TABLA DE POSICIONES - GRUPO A")
    print("="*70)
    print(df.to_string())
    print("="*70)
    print("  PJ=Partidos Jugados  PG=Ganados  PE=Empatados  PP=Perdidos")
    print("  GF=Goles a Favor  GC=Goles en Contra  DG=Diferencia de Goles")


def ver_partidos():
    """Muestra el historial de partidos registrados usando pandas."""
    if not partidos:
        print("\n No hay partidos registrados aún.")
        return

    filas = []
    for l, gl, v, gv in partidos:
        if gl > gv:
            resultado = f"Victoria {l}"
        elif gl < gv:
            resultado = f"Victoria {v}"
        else:
            resultado = "Empate"
        filas.append({
            "Local":    l,
            "GL": gl,
            "GV": gv,
            "Visitante": v,
            "Resultado": resultado,
        })

    df = pd.DataFrame(filas)
    df.index += 1
    df.index.name = "N°"

    print("\n=== PARTIDOS JUGADOS ===")
    print(df.to_string())


# ============================================================
#  MENÚ PRINCIPAL
# ============================================================

def menu():
    print("\n" + "█"*50)
    print("█  GESTIÓN GRUPO DEL MUNDIAL  -  LÓGICA DE PROG.  █")
    print("█"*50)
    print("  1. Ver tabla de posiciones")
    print("  2. Ver partidos jugados")
    print("  3. Salir")
    print("-"*50)


def main():
    print("\n ¡Bienvenido al gestor de grupo del Mundial!")
    cargar_datos_iniciales()          # <-- carga automática al iniciar
    while True:
        menu()
        opcion = input("  Elige una opción (1-3): ").strip()

        if opcion == "1":
            mostrar_tabla()
        elif opcion == "2":
            ver_partidos()
        elif opcion == "3":
            print("\n ¡Hasta luego! Buena suerte en el parcial.\n")
            break
        else:
            print(" Opción inválida. Intenta de nuevo.")


# ============================================================
#  PUNTO DE ENTRADA
# ============================================================
if __name__ == "__main__":
    main()