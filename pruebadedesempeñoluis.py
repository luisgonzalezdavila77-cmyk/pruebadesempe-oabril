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
"descripcion": "leer 3 capitulos ",
"prioridad": "media",
"estado": "pendiente"
}
}



#=========================
#FUNCIONES
#=========================
def registrar_tarea(tareas):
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

print("✅ Tarea registrada correctamente\n")

def consultar_tareas(tareas):
    if len(tareas) == 0:
        print("No hay tareas registradas\n")
    return

for clave, tarea in tareas.items():
    print(f"""

ID: {tarea["id"]}
Título: {tarea["titulo"]}
Descripción: {tarea["descripcion"]}
Prioridad: {tarea["prioridad"]}
Estado: {tarea["estado"]}

""")

def buscar_tarea(tareas):
    criterio = input("Buscar por (id/titulo/estado): ")

encontrado = None

if criterio == "id":
    id_buscar = int(input("Ingrese ID: "))
    encontrado = tareas.get(id_buscar, None)

else:
    valor = input("Ingrese valor a buscar: ")
    for clave, tarea in tareas.items():
        if tarea[criterio] == valor:
            encontrado = tarea

print("\nResultado:")
print(encontrado if encontrado else "❌ No encontrado\n")

def actualizar_tarea(tareas):
    id_tarea = int(input("Ingrese ID de la tarea a actualizar: "))

if id_tarea in tareas:
    print("1. Título")
    print("2. Descripción")
    print("3. Prioridad")
    print("4. Estado")

    opcion = input("Seleccione campo a actualizar: ")

    if opcion == "1":
        tareas[id_tarea]["titulo"] = input("Nuevo título: ")
    elif opcion == "2":
        tareas[id_tarea]["descripcion"] = input("Nueva descripción: ")
    elif opcion == "3":
        tareas[id_tarea]["prioridad"] = input("Nueva prioridad: ")
    elif opcion == "4":
        tareas[id_tarea]["estado"] = input("Nuevo estado: ")

    print("✅ Tarea actualizada\n")
else:
    print("❌ Tarea no encontrada\n")

def eliminar_tarea(tareas):
    id_tarea = int(input("Ingrese ID a eliminar: "))

if id_tarea in tareas:
    del tareas[id_tarea]
    print(" Tarea eliminada\n")
else:
    print("❌ No existe esa tarea\n")
def menu():
    opcion = ""
#==========================
menu.PRINCIPAL
#=========================

def menu():
    opcion = ""

while opcion != "6":
    print("""



    Registrar tarea

    Consultar tareas

    Buscar tarea

    Actualizar tarea

    Eliminar tarea

    Salir
    """)

    opcion = input("Seleccione una opción: ")
            
        if opcion == "1":
         registrar_tarea(tareas)
        elif opcion == "2":
           consultar_tareas (tareas)
        elif opcion == "3":
         buscar_tarea(tareas)
        elif opcion == "4":
         actualizar_tarea(tareas)
        elif opcion == "5":
         eliminar_tarea(tareas)
        elif opcion == "6":
         print("Saliendo del sistema...")
        else:
         print("Opción inválida\n")
