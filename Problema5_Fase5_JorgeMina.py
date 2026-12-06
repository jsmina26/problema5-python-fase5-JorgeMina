# Fase 5 - Evaluación Final POA
# Problema 5: Registro y clasificación de horas semanales
# Estudiante: Jorge Stiven Mina Mosquera

def evaluar_jornada(horas_dias):
    """Calcula el total de horas semanales y clasifica la jornada."""
    total_horas = 0
    for hora in horas_dias:
        total_horas += hora
        
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"
        
    return total_horas, clasificacion

def main():
    # Matriz con formato: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
    equipo_trabajo = [
        ["Andrés Gómez", 8, 8, 9, 8, 9],
        ["Laura Martínez", 8, 8, 8, 8, 8],
        ["Carlos Ruiz", 9, 9, 8, 9, 8],
        ["Sofía Torres", 7, 8, 8, 7, 8]
    ]
    
    print("=== INFORME SEMANAL DE HORAS TRABAJADAS ===\n")
    
    for recurso in equipo_trabajo:
        nombre = recurso[0]
        horas_semana = recurso[1:6]
        total, estado = evaluar_jornada(horas_semana)
        print(f"Recurso: {nombre} | Total horas: {total} | Jornada: {estado}")

if __name__ == "__main__":
    main()