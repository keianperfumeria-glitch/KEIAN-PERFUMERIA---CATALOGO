# Leer el contenido actual del archivo para no perder la estructura previa
with open("catalogo_keian_premium.html", "r", encoding="utf-8") as f:
    current_html = f.read()

# Actualizar el número de WhatsApp de ejemplo al número real proporcionado por el usuario
# El número es 3246026609. El prefijo de Colombia es 57.
new_whatsapp = "573246026609"
updated_html = current_html.replace("573000000000", new_whatsapp)

# Guardar el archivo actualizado
updated_file_name = "catalogo_keian_premium_v2.html"
with open(updated_file_name, "w", encoding="utf-8") as f:
    f.write(updated_html)

print(f"Archivo actualizado generado: {updated_file_name}")