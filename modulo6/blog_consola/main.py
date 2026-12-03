from blog import Blog, cargar_posts, ejecutar_menu

def main():
    print("Cargando datos desde posts.json...")
    posts_iniciales = cargar_posts()

    mi_blog = Blog(posts_iniciales)
    print(f"Se cargaron {len(mi_blog.obtener_posts())} publicaciones.")

    ejecutar_menu(mi_blog)

if __name__ == "__main__":
    main()