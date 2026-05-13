from fpdf import FPDF

# 1. FUNCIÓN DE VALIDACIÓN (El "Guardia")
def pedir_numero(mensaje):
    """
    Esta función se asegura de que el usuario ingrese un número.
    Si ingresa letras, le avisa y le vuelve a preguntar.
    """
    while True:
        dato = input(mensaje)
        try:
            return int(dato)
        except ValueError:
            print(f"❌ Error: '{dato}' no es un número válido. Por favor, ingresá solo números.")

# 2. RECOPILACIÓN DE DATOS CON VALIDACIÓN
proyecto = input("Descripción del proyecto: ")
horas = pedir_numero("Horas totales estimadas: ")
valor_hora = pedir_numero("Precio de tu hora (USD): ")
plazo = input("Plazo de entrega (ej: 2 semanas): ")

# 3. CÁLCULOS (Ya no necesitan 'int()' porque la función ya devolvió números)
valor_total = horas * valor_hora

# 4. GENERACIÓN DEL PDF (Configuración del lienzo)
pdf = FPDF()
pdf.add_page()
pdf.image("template.png", x=0, y=0, w=210, h=297)

# --- DISEÑO: MARCO Y CABECERA ---
pdf.set_draw_color(50, 50, 150) 
pdf.set_line_width(1.5)
pdf.rect(5, 5, 200, 287) 

pdf.set_fill_color(50, 50, 150)
pdf.rect(0, 0, 210, 40, 'F')
pdf.set_font("Arial", 'B', 24)
pdf.set_text_color(255, 255, 255)
pdf.text(15, 28, "PROPUESTA TÉCNICA 2026")

# --- TARJETA DE DATOS ---
pdf.set_fill_color(255, 255, 255)
pdf.set_draw_color(200, 200, 200)
pdf.rect(10, 130, 190, 90, 'FD')

pdf.set_font("Arial", 'B', 16)
pdf.set_text_color(50, 50, 150)
pdf.text(20, 145, "DETALLES DEL PROYECTO")

# --- DISTRIBUCIÓN DE DATOS ---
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
    pdf.set_font("Arial", 'B', 12)
    pdf.text(20, y_pos, etiqueta)
    pdf.set_font("Arial", '', 12)
    pdf.text(60, y_pos, valor)
    y_pos += 12

# --- PRECIO FINAL DESTACADO ---
pdf.set_font("Arial", 'B', 20)
pdf.set_text_color(200, 0, 0)
pdf.text(20, 210, f"TOTAL: USD {valor_total}")

# 5. SALIDA
pdf.output("Presupuesto_Innovacion.pdf")
print("¡Documento generado con éxito en tu carpeta!")