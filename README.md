Este es un script de automatización desarrollado en Python diseñado para generar documentos PDF profesionales de presupuestos e informes técnicos. El objetivo principal es transformar datos de entrada simples en un documento con diseño de alta calidad, listo para ser entregado a clientes.



🚀 Funcionalidades

Interfaz de Consola: Solicita datos básicos como nombre del proyecto, horas de trabajo y valores monetarios.



Lógica de Cálculo: Procesa automáticamente el valor total de la inversión basándose en la carga horaria.



Diseño Profesional: Genera un PDF con marco de encuadre, cabecera con contraste, iconografía opcional y una tarjeta de datos estructurada.



🛠️ Tecnologías Utilizadas

Lenguaje: Python 3.14



Librería: FPDF (para la generación y manipulación de documentos PDF).



📋 Requisitos Previos

Para ejecutar este script, necesitás tener instalada la librería fpdf. Podés instalarla abriendo tu terminal (Warp o PowerShell) y escribiendo:



Bash

pip install fpdf

Recursos Necesarios

El script busca los siguientes archivos en la misma carpeta donde se encuentra:



template.png: Una imagen de fondo de 210x297mm (tamaño A4) que actúa como base del diseño. Es obligatoria para que el script no falle.



icono.png: (Opcional) Un logo o icono para la esquina superior derecha.



💻 Instrucciones de Uso

Asegurate de tener el archivo template.png en la misma carpeta que el script.



Ejecutá el script desde la terminal:



Bash

python nombre\_de\_tu\_script.py

Ingresá los datos solicitados (Proyecto, Horas, Precio, Plazo).



El sistema generará automáticamente un archivo llamado Presupuesto\_Innovacion.pdf.



📁 Estructura del Proyecto

script.py: Código fuente con la lógica de generación.



template.png: Fondo gráfico del documento.



Presupuesto\_Innovacion.pdf: Resultado final del proceso.

