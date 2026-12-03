def mostrar_bienvenida():
    print("-----------------------------")
    print("Bienvenido al blog de Python")
    print("-----------------------------")

def mostrar_menu():
    print("=== MENÚ ===")
    print("1. Ver posts")
    print("2. Crear post")
    print("3. Salir")

def mostrar_post(titulo, estado):
    print(f"[{estado}] {titulo}")

mostrar_bienvenida()
mostrar_menu()
mostrar_post("Mi primer post", "publicado")
mostrar_post("Funciones y parámetros", "borrador")
