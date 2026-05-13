from fpdf import FPDF # Importamos el "superpoder" 

# 1. ENTRADA DE DATOS (Mantenemos la lógica de la Clase 1) 
proyecto = input("Nombre del Proyecto: ")
horas = input("Horas Estimadas: ")
valor_hora = input("Precio por Hora (USD): ")
plazo = input("Plazo de entrega: ")

# 2. PROCESAMIENTO (Cálculo matemático con conversión de tipo) 
valor_total = int(horas) * int(valor_hora)

# 3. CREACIÓN DEL DOCUMENTO PREMIUM
pdf = FPDF()
pdf.add_page() # Creamos la página [9]

# FONDO: Colocamos la imagen en la esquina (0,0) 
pdf.image("template.png", x=0, y=0, w=210, h=297) 

# --- MEJORA 1: EL TÍTULO (Contraste y Diferenciación) ---
pdf.set_font("Arial", 'B', 24) # 'B' es para Bold (Negrita)
pdf.set_text_color(50, 50, 150) # Color azul oscuro (R, G, B)
pdf.text(15, 30, "PRESUPUESTO DE CONSULTORÍA")

# --- MEJORA 2: RECUADRO DE CONTRASTE ---
# Dibujamos un rectángulo gris claro detrás de los datos para que no se pierdan con el fondo
pdf.set_fill_color(240, 240, 240) # Gris muy claro
pdf.rect(105, 135, 95, 80, 'F') # Dibujamos el rectángulo (x, y, ancho, alto, 'F' de Fill)

# --- MEJORA 3: ETIQUETAS Y DATOS (Jerarquía) ---
pdf.set_text_color(0, 0, 0) # Volvemos al negro para los datos
pdf.set_font("Arial", 'B', 12) # Negrita para la etiqueta

# Usamos una estructura de coordenadas similar a la clase pero mejorada 
# Colocamos la Etiqueta (Negrita) y el Dato (Normal)
y_inicial = 145

labels = ["Proyecto:", "Horas:", "Valor Hora:", "Plazo:", "TOTAL:"]
datos = [proyecto, horas, f"${valor_hora}", plazo, f"${valor_total}"]

for i in range(len(labels)):
    pdf.set_font("Arial", 'B', 12)
    pdf.text(110, y_inicial + (i*12), labels[i])
    
    pdf.set_font("Arial", '', 12) # Quitamos la negrita para el dato
    pdf.text(140, y_inicial + (i*12), str(datos[i])) # Convertimos a texto 

# --- SALIDA ---
pdf.output("Presupuesto_Premium_Daniel.pdf")
print("---------------------------------------")
print("¡ÉXITO! Se ha generado tu presupuesto con jerarquía visual.")
print(f"Búscalo en: C:\\Users\\DANIEL\\OneDrive\\Escritorio\\Proyecto_Consultoria")