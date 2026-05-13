from fpdf import FPDF

# 1. DATOS (Lógica de la Clase 1)
proyecto = input("Proyecto: ")
horas = input("Horas: ")
valor_hora = input("Precio/Hora: ")
plazo = input("Plazo: ")
valor_total = int(horas) * int(valor_hora)

# 2. CONFIGURACIÓN DEL LIENZO
pdf = FPDF()
pdf.add_page() # 1. La hoja en blanco 

# 2. El fondo (Template) - DEBE IR PRIMERO
pdf.image("template.png", x=0, y=0, w=210, h=297)

# 3. Elementos Decorativos (Marcos, Rectángulos, Colores)
pdf.set_draw_color(50, 50, 150) 
pdf.set_line_width(1.5)
pdf.rect(5, 5, 200, 287) # El marco se dibuja ahora

# 4. EL ICONO (Ahora es la capa superior)
# Lo movemos aquí para que "pise" al fondo y al marco
pdf.image("icono.png", x=170, y=10, w=25) 

# 5. TEXTOS (Se escriben sobre todo lo anterior) 
pdf.set_font("Arial", 'B', 12)
pdf.set_text_color(255, 255, 255) # Texto blanco para contraste
pdf.text(15, 28, "PROPUESTA TÉCNICA 2026")

# --- VALOR AGREGADO: ICONOGRAFÍA (IMÁGENES ALECCIONADORAS) ---
# Nota: Debes tener un archivo 'icono.png' en la carpeta. 
# Si no lo tienes, comenta esta línea con un # al inicio.
# pdf.image("icono.png", x=160, y=10, w=30) 

# --- VALOR AGREGADO: TARJETA DE DATOS CON CONTRASTE ALTO ---
pdf.set_fill_color(255, 255, 255)
pdf.set_draw_color(200, 200, 200)
pdf.rect(10, 130, 190, 90, 'FD') # 'FD' rellena y dibuja el borde

# Título interno de la tarjeta
pdf.set_font("Arial", 'B', 16)
pdf.set_text_color(50, 50, 150)
pdf.text(20, 145, "DETALLES DEL PROYECTO")

# --- DISTRIBUCIÓN DE DATOS (Coordenadas precisas)  ---
pdf.set_font("Arial", '', 12)
pdf.set_text_color(0, 0, 0)

y_pos = 160
campos = [
    ("Descripción:", proyecto),
    ("Carga Horaria:", f"{horas} horas"),
    ("Inversión/Hora:", f"USD {valor_hora}"),
    ("Plazo Estimado:", plazo)
]

for etiqueta, valor in campos:
    pdf.set_font("Arial", 'B', 12) # Negrita para etiqueta
    pdf.text(20, y_pos, etiqueta)
    pdf.set_font("Arial", '', 12) # Normal para dato
    pdf.text(60, y_pos, valor)
    y_pos += 12

# --- VALOR AGREGADO: DESTACADO DE PRECIO FINAL ---
pdf.set_font("Arial", 'B', 20)
pdf.set_text_color(200, 0, 0) # Rojo para el total (Contraste de urgencia/valor)
pdf.text(20, 210, f"TOTAL: USD {valor_total}")

# 3. SALIDA
pdf.output("Presupuesto_Innovacion.pdf")
print("¡Documento de diseño generado con éxito!")