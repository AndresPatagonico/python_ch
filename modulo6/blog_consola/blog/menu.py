from blog.modelos import Autor, Post
from blog.datos import guardar_posts
from blog.validaciones import pedir_texto_no_vacio, pedir_opcion_menu, procesar_tags
from blog.operaciones import mostrar_lista_posts

def mostrar_menu_principal():
    """Imprime las opciones disponibles en la consola."""
    print("\n" + "=" * 40)
    print("      --- MENU DEL BLOG ---")
    print("=" * 40)
    print("1. Ver todos los posts")
    print("2. Buscar por título")
    print("3. Filtrar por tag")
    print("4. Crear nuevo post")
    print("5. Validar posts")
    print("6. Guardar posts en JSON")
    print("7. Salir")
    print("=" * 40)

def ejecutar_menu(blog):
    opciones_validas = ["1", "2", "3", "4", "5", "6", "7"]
    
    while True:
        mostrar_menu_principal()
        opcion = pedir_opcion_menu(opciones_validas)
        
        if opcion == "1":
            print("\n--- TODOS LOS POSTS ---")
            posts = blog.obtener_posts()
            mostrar_lista_posts(posts)
            
        elif opcion == "2":
            print("\n--- BUSCAR POR TÍTULO ---")
            termino = pedir_texto_no_vacio("Ingrese el término de búsqueda: ")
            resultados = blog.buscar_por_titulo(termino)
            mostrar_lista_posts(resultados)
            
        elif opcion == "3":
            print("\n--- FILTRAR POR TAG ---")
            tag = pedir_texto_no_vacio("Ingrese la etiqueta a buscar: ")
            resultados = blog.filtrar_por_tag(tag)
            mostrar_lista_posts(resultados)
            
        elif opcion == "4":
            print("\n--- CREAR NUEVO POST ---")
            nuevo_id = len(blog.obtener_posts()) + 1
            titulo = pedir_texto_no_vacio("Ingrese el título del post: ")
            contenido = pedir_texto_no_vacio("Ingrese el contenido del post: ")
            
            print("\nDatos del Autor:")
            nombre_autor = pedir_texto_no_vacio("Nombre del autor: ")
            bio_autor = input("Biografía del autor (opcional): ").strip()
            if not bio_autor:
                bio_autor = "Sin biografía"
                
            autor_obj = Autor(nombre=nombre_autor, bio=bio_autor)
            
            tags_input = input("Ingrese tags separados por coma (ej: python, poo): ")
            tags_lista = procesar_tags(tags_input)
            
            nuevo_post = Post(
                id=nuevo_id,
                titulo=titulo,
                contenido=contenido,
                autor=autor_obj,
                tags=tags_lista,
                estado="borrador"
            )
            
            blog.agregar_post(nuevo_post)
            print(f"\nPost '{titulo}' creado exitosamente e ingresado al Blog.")
            
        elif opcion == "5":
            print("\n--- VALIDAR POSTS ---")
            posts_validos = blog.validar_posts()
            total_posts = len(blog.obtener_posts())
            print(f"Posts válidos: {len(posts_validos)} de {total_posts}")
            mostrar_lista_posts(posts_validos)
            
        elif opcion == "6":
            print("\n--- GUARDAR POSTS EN JSON ---")
            if guardar_posts(blog):
                print("Datos guardados correctamente en 'posts.json'.")
                
        elif opcion == "7":
            confirmacion = input("\n¿Desea guardar los cambios en 'posts.json' antes de salir? (s/n): ").strip().lower()
            if confirmacion == "s":
                if guardar_posts(blog):
                    print("Cambios guardados correctamente.")
            elif confirmacion == "n":
                print("Saliendo sin guardar los cambios en el archivo.")
                
            print("¡Gracias vuelvas prontos.\n")
            break