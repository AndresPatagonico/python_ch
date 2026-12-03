# Diccionario que representa un post
post_ejemplo = {
    "titulo": "Mi primer post",
    "vistas": 10,
    "estado": "publicado"
}

def actualizar_vistas(post, cantidad_str):
    print(f"--- Iniciando actualización para: {post['titulo']} ---")
    
    try:
        # 1. Convertimos el string a entero y lo sumamos a las vistas
        incremento = int(cantidad_str)
        post["vistas"] += incremento
        print(f"Vistas actualizadas con éxito. Total actual: {post['vistas']}")
        
    except ValueError:
        # 2. Capturamos el ValueError si ingresan letras o símbolos inválidos
        print("Error: La cantidad ingresada debe ser un número entero válido.")
        
    finally:
        # 3. El finally se ejecuta siempre al terminar el bloque
        print("Proceso de actualización finalizado")

# No cambies estas llamadas, sirven para probar tu código
print("Prueba 1: Entrada válida")
actualizar_vistas(post_ejemplo, "5")

print("\nPrueba 2: Entrada inválida")
actualizar_vistas(post_ejemplo, "letra")

"""
    Correcciones:
    Considerar la estructura de salida: Si bien el mensaje es correcto, a veces es útil retornar un booleano (True/False) desde 
    la función en lugar de solo imprimir, para que otras partes del código sepan si la actualización fue un éxito o un fallo
"""