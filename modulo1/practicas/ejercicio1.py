# 1. Crea una lista llamada 'posts' con al menos 5 títulos de publicaciones (strings)
posts = ["Los Chihuahuas", "Baruc", "Rubi", "Merengue", "Tango"]

print("---")
# 2. Imprime el primer y el último post usando índices (usando [-1] para el último)
print("Primer post:", posts[0])
print("Último post:", posts[-1])

# 3. Agrega un nuevo post al final de la lista usando .append()
posts.append("Milo")

# 4. Elimina un post de la lista usando .pop() y guarda lo que se borró
eliminado = posts.pop(0)
print(f"Post eliminado: {eliminado}")

# Recorre la lista final elemento por elemento con su índice usando enumerate()
print("\n--- LISTADO DE POSTS ACTUALIZADO ---")
for i, post in enumerate(posts):
    print(f"[{i}] {post}")