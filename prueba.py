# Sistema de Gestión de Tareas
tareas = {
    1: {
        "id": 1,
        "titulo": "Hacer ejercicio",
        "descripcion": "Entrenar 30 minutos",
        "prioridad": "alta",
        "estado": "pendiente"
    },
    2: {
        "id": 2,
        "titulo": "Estudiar la biblia",
        "descripcion": "Leer 3 capítulos",
        "prioridad": "media",
        "estado": "pendiente"
    }
}

# =========================
# FUNCIONES PRINCIPALES
# =========================

def registrar_tarea(tareas):
    """Registra una nueva tarea en el sistema"""
    id_tarea = int(input("Ingrese ID: "))
    titulo = input("Ingrese título: ")
    descripcion = input("Ingrese descripción: ")
    prioridad = input("Prioridad (alta/media/baja): ")
    estado = "pendiente"

    tareas[id_tarea] = {
        "id": id_tarea,
        "titulo": titulo,
        "descripcion": descripcion,
        "prioridad": prioridad,
        "estado": estado
    }
    print(" Tarea registrada correctamente\n")

def consultar_tareas(tareas):
    """Muestra todas las tareas registradas"""
    if len(tareas) == 0:
        print("❌ No hay tareas registradas\n")
        return
    
    print("\n LISTA DE TAREAS:\n")
    for clave, tarea in tareas.items():
        print(f"ID: {tarea['id']}")
        print(f"Título: {tarea['titulo']}")
        print(f"Descripción: {tarea['descripcion']}")
        print(f"Prioridad: {tarea['prioridad']}")
        print(f"Estado: {tarea['estado']}")
        print("-" * 40)

def buscar_tarea(tareas):
    """Busca una tarea por ID, título o estado"""
    criterio = input("Buscar por (id/titulo/estado): ").lower()

    if criterio == "id":
        try:
            id_buscar = int(input("Ingrese ID: "))
            encontrado = tareas.get(id_buscar, None)
        except ValueError:
            print("❌ ID inválido\n")
            return
    else:
        valor = input("Ingrese valor a buscar: ").lower()
        encontrado = None
        for clave, tarea in tareas.items():
            if criterio in tarea and valor in tarea[criterio].lower():
                encontrado = tarea
                break

    if encontrado:
        print("\n✅ RESULTADO ENCONTRADO:")
        print(f"ID: {encontrado['id']}")
        print(f"Título: {encontrado['titulo']}")
        print(f"Descripción: {encontrado['descripcion']}")
        print(f"Prioridad: {encontrado['prioridad']}")
        print(f"Estado: {encontrado['estado']}\n")
    else:
        print("❌ No se encontró la tarea\n")

def actualizar_tarea(tareas):
    """Actualiza una tarea existente"""
    try:
        id_tarea = int(input("Ingrese ID de la tarea a actualizar: "))
    except ValueError:
        print("❌ ID inválido\n")
        return

    if id_tarea in tareas:
        print("\n Campos disponibles:")
        print("1. Título")
        print("2. Descripción") 
        print("3. Prioridad")
        print("4. Estado")
        
        opcion = input("Seleccione campo a actualizar (1-4): ")
        
        if opcion == "1":
            tareas[id_tarea]["titulo"] = input("Nuevo título: ")
        elif opcion == "2":
            tareas[id_tarea]["descripcion"] = input("Nueva descripción: ")
        elif opcion == "3":
            tareas[id_tarea]["prioridad"] = input("Nueva prioridad (alta/media/baja): ")
        elif opcion == "4":
            tareas[id_tarea]["estado"] = input("Nuevo estado (pendiente/completada/en_progreso): ")
        else:
            print("❌ Opción inválida\n")
            return
            
        print("✅ Tarea actualizada correctamente\n")
    else:
        print("❌ Tarea no encontrada\n")

def eliminar_tarea(tareas):
    """Elimina una tarea del sistema"""
    try:
        id_tarea = int(input("Ingrese ID a eliminar: "))
    except ValueError:
        print("❌ ID inválido\n")
        return

    if id_tarea in tareas:
        print(f"🗑️  ¿Está seguro de eliminar la tarea '{tareas[id_tarea]['titulo']}'? (s/n): ")
        confirmacion = input().lower()
        if confirmacion == 's':
            del tareas[id_tarea]
            print("✅ Tarea eliminada correctamente\n")
        else:
            print("❌ Eliminación cancelada\n")
    else:
        print("❌ No existe esa tarea\n")

# ==========================
# MENÚ PRINCIPAL
# ==========================

def menu():
    """Muestra y ejecuta el menú principal"""
    while True:
        print("\n" + "="*50)
        print("          GESTOR DE TAREAS")
        print("="*50)
        print("1.  Registrar tarea")
        print("2.  Consultar tareas") 
        print("3.  Buscar tarea")
        print("4.   Actualizar tarea")
        print("5.   Eliminar tarea")
        print("6.  Salir")
        print("="*50)
        
        opcion = input("Seleccione una opción (1-6): ").strip()
        
        if opcion == "1":
            registrar_tarea(tareas)
        elif opcion == "2":
            consultar_tareas(tareas)
        elif opcion == "3":
            buscar_tarea(tareas)
        elif opcion == "4":
            actualizar_tarea(tareas)
        elif opcion == "5":
            eliminar_tarea(tareas)
        elif opcion == "6":
            print("\n👋 ¡Gracias por usar el Gestor de Tareas!")
            break
        else:
            print("❌ Opción inválida. Intente nuevamente.\n")

# ==========================
# INICIO DEL PROGRAMA
# ==========================
if __name__ == "__main__":
    menu()