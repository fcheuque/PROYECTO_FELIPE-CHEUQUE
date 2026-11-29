# Declaración y Registro de Uso de Inteligencia Artificial (`uso-ia.md`)

**Asignatura:** Programación 2 — Departamento de Ingeniería Informática, Universidad Católica de Temuco  
**Proyecto:** Sistema de Gestión y Cobro de Estacionamiento  
**Autor:** Felipe Hernán Cheuque Rebolledo 
**Herramienta utilizada:** Asistente de IA (LLM)  

---

## 1. Propósito del Uso de IA

Durante el desarrollo individual de este proyecto integrador, se utilizó un asistente de inteligencia artificial como herramienta de apoyo técnico, consultoría de arquitectura y revisión de sintaxis. El objetivo fue acelerar la estructuración modular del sistema, contrastar buenas prácticas en Python y verificar el cumplimiento estricto de los requisitos funcionales y no funcionales establecidos en el enunciado.

---

## 2. Áreas de Apoyo y Trazabilidad

| Etapa del Proyecto | Uso específico de la IA | Intervención, Validación y Ajuste del Autor |
| :--- | :--- | :--- |
| **Arquitectura y Modularización** | Sugerencia de separación de responsabilidades en carpetas (`domain/`, `models/`, `services/`, `ui/`). | Se definió la estructura final sin archivos innecesarios. |
| **Persistencia con SQLAlchemy** | Generación de plantillas iniciales para las entidades ORM (`Vehiculo`, `Estadia`, `Suscripcion`, `Pago`) y manejo de sesiones. | Se instaló SQLAlchemy en el entorno local, se ajustaron las relaciones uno-a-muchos / uno-a-uno y se validó la atomicidad con `commit()` y `rollback()`. |
| **Programación Funcional** | Apoyo en la redacción de funciones puras (`tiene_suscripcion_vigente`, `calcular_reporte_recaudacion`, `formatear_historial_tabla`) usando `filter`, `map`, `reduce` y `lambda`. | Se comprobó que las funciones no tuvieran efectos secundarios ni dependencia directa de la base de datos o la interfaz gráfica. |
| **Interfaz Gráfica (Tkinter)** | Estructuración base de pestañas (`ttk.Notebook`), formularios y tablas (`ttk.Treeview`). | Se depuraron errores de integración en los manejadores de eventos (`AttributeError`), se ajustaron formatos de fecha y se probaron mensajes de error ante entradas inválidas. |
| **Pruebas y Documentación** | Generación de base para el script de datos de prueba (`seed.py`), código Mermaid/PlantUML para el diagrama de clases y estructura del `README.md`. | Se ejecutaron los 9 casos mínimos de verificación en local, se personalizó la documentación y se verificó la coherencia entre el diagrama UML y el código fuente final. |

---

## 3. Compromiso de Autoría y Defensa Técnica

* Todo el código generado o asistido fue **revisado, integrado, ejecutado y depurado manualmente** en el entorno de desarrollo local.
* Se realizaron **commits progresivos** en GitHub reflejando la evolución real de cada módulo del sistema.
* El autor comprende en su totalidad el funcionamiento de cada clase, función pura, consulta ORM y flujo de interfaz, estando plenamente capacitado para explicar y fundamentar las decisiones de diseño durante la presentación y defensa oral del proyecto.
