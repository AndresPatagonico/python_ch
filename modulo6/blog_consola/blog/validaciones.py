def pedir_texto_no_vacio(mensaje):
    while True:
        entrada = input(mensaje).strip()
        if entrada:
            return entrada
        print("Error: Este campo no puede estar vacío. Reintente.")

def pedir_opcion_menu(opciones_validas):
    while True:
        opcion = input("\nIngrese una opción: ").strip()
        if opcion in opciones_validas:
            return opcion
        print(f"Opción inválida. Ingrese una opción entre {opciones_validas[0]} y {opciones_validas[-1]}.")

def procesar_tags(tags_input):
    if not tags_input.strip():
        return []
    return [tag.strip().lower() for tag in tags_input.split(",") if tag.strip()]