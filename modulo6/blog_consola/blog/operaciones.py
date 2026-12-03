from blog.modelos import Autor

def mostrar_post_detalle(post):
    nombre_autor = post.autor.nombre if isinstance(post.autor, Autor) else post.autor
    bio_autor = post.autor.bio if isinstance(post.autor, Autor) else "Sin biografía"
    tags_str = ", ".join(post.tags) if post.tags else "Sin tags"
    
    print("-" * 50)
    print(f"[{post.id}] {post.titulo.upper()} ({post.estado})")
    print(f"Autor: {nombre_autor} | Bio: {bio_autor}")
    print(f"Tags: {tags_str}")
    print(f"Contenido: {post.contenido}")
    print("-" * 50)

def mostrar_lista_posts(posts):
    if not posts:
        print("\nNo se encontraron publicaciones.")
        return
        
    print(f"\nSe encontraron {len(posts)} publicación(es):")
    for post in posts:
        mostrar_post_detalle(post)