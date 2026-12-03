"""
Desafío extra
Crea dos sets:

etiquetas_post_1
etiquetas_post_2
Cada uno debe tener etiquetas de un post distinto.

Luego muestra:

todas las etiquetas combinadas,
las etiquetas que tienen en común,
las etiquetas que están solo en el primer post.
"""

etiquetas_post_1 = {"Python", "Django", "Backend"}
etiquetas_post_2 = {"Python", "Flask", "Backend"}

todas = etiquetas_post_1 | etiquetas_post_2
comunes = etiquetas_post_1 & etiquetas_post_2
solo_post_1 = etiquetas_post_1 - etiquetas_post_2
solo_post_2 = etiquetas_post_2 - etiquetas_post_1

print("Todas las etiquetas:", todas)
print("Etiquetas en común:", comunes)
print("Solo en el post 1:", solo_post_1)
print("Solo en el post 2:", solo_post_2)
