# Sistema de Gestión y Cobro de Estacionamiento

Proyecto integrador de la asignatura **Programación 2** (Departamento de Ingeniería Informática, Universidad Católica de Temuco).  
Aplicación de escritorio desarrollada en **Python** que permite administrar el ingreso y salida de vehículos, gestionar suscripciones mensuales, calcular cobros polimórficos y consultar reportes de recaudación mediante persistencia en **SQLite** con **SQLAlchemy** e interfaz gráfica en **Tkinter**.

---

## Integrante y Modalidad de Desarrollo

* **Modalidad:** Individual.
* **Nombre:** Felipe Hernán Cheuque Rebolledo
* **Docente:** Ricardo Soto Catalán

### Distribución de Tareas
Al desarrollarse de manera individual, todas las etapas del sistema fueron diseñadas, implementadas y probadas en commits progresivos:
1. Modelado de datos y persistencia con SQLAlchemy (`models/`).
2. Lógica de dominio, encapsulamiento y polimorfismo en modalidades de cobro (`domain/`).
3. Funciones puras, filtros y reportes con programación funcional (`services/funcional.py`).
4. Controlador de reglas de negocio y transacciones atómicas (`services/gestor.py`).
5. Interfaz gráfica de usuario y manejo de excepciones en Tkinter (`ui/`).
6. Pruebas de verificación, documentación técnica y diagramas UML.

---

## Estructura del Proyecto

```text
proyecto_estacionamiento/
├── domain/
│   └── modalidades.py      # Clases POO: ModalidadCobro (ABC), CobroPorMinuto, CobroDiario, CobroMensual
├── models/
│   └── database.py         # Modelos ORM SQLAlchemy (Vehiculo, Estadia, Suscripcion, Pago) y SQLite
├── services/
│   ├── funcional.py        # Funciones puras con filter, map, reduce y lambda
│   └── gestor.py           # Reglas de negocio, validaciones y transacciones (commit/rollback)
├── ui/
│   └── app.py              # Interfaz gráfica en Tkinter (formularios, tablas Treeview y reportes)
├── main.py                 # Punto de entrada de la aplicación
└── README.md               # Documentación del proyecto
```

---

## Tarifas Configuradas 

Las tarifas están definidas en `services/gestor.py`:

| Modalidad | Regla de Cobro | Tarifa |
| :--- | :--- | :--- |
| **Por Minuto** | Se cobra por cada minuto de permanencia; fracciones se redondean hacia arriba (mínimo 1 minuto). | **$30 CLP / min** |
| **Diaria** | Se cobra por bloques de 24 horas desde el ingreso; fracciones adicionales se cobran como día completo (mínimo 1 día). | **$8.000 CLP / día** |
| **Mensual** | Suscripción de 30 días consecutivos pagada al contratar. Cubre todas las estadías iniciadas durante su vigencia ($0 al salir). | **$65.000 CLP / 30 días** |

---

## Requisitos e Instalación

### Prerrequisitos
* **Python 3.10 o superior** (con soporte para `tkinter` incluido).
* **Git** (opcional, para clonar el repositorio).

### Pasos de Instalación
1. Clonar o descargar este repositorio en tu equipo:
   ```bash
   git clone https://github.com/fcheuque/PROYECTO_FELIPE-CHEUQUE
   cd PROYECTO_FELIPE-CHEUQUE
   ```

2. (Opcional) Crear y activar un entorno virtual:
   ```bash
   python -m venv .venv
   # En Windows:
   .venv\Scripts\activate
   # En Linux/macOS:
   source .venv/bin/activate
   ```

3. Instalar la dependencia requerida (`SQLAlchemy`):
   ```bash
   pip install SQLAlchemy
   ```

---

## Ejecución de la Aplicación

Para iniciar el sistema, ejecuta desde la carpeta raíz del proyecto:

```bash
python main.py
```

* Al iniciarse por primera vez, la aplicación creará automáticamente el archivo de base de datos `estacionamiento.db` en la raíz del proyecto.
* Todos los datos registrados se conservan al cerrar y volver a abrir el programa.

---

## Ejemplo de Uso y Verificación

1. **Registrar un vehículo:** En la pestaña **"Vehículos y Suscripciones"**, ingresa una patente (ej. `ABCD12`), nombre del propietario y teléfono, y haz clic en *Guardar Vehículo*.
2. **Registrar ingreso y salida con fecha personalizada (para pruebas):**
   * Ve a la pestaña **"Ingresos y Salidas"**.
   * Ingresa la patente `ABCD12`, selecciona la modalidad `MINUTO` y escribe como fecha de ingreso `2026-11-28 10:00`.
   * En el panel derecho (*Registrar Salida y Cobro*), ingresa `ABCD12` y fecha de salida `2026-11-28 10:02`.
   * El sistema calculará 2 minutos ($60 CLP), registrará el pago y actualizará tanto la tabla de vehículos activos como el historial.
3. **Suscripción mensual:** En **"Vehículos y Suscripciones"**, contrata una suscripción para `ABCD12`. Al volver a registrar un ingreso para esa patente, el sistema detectará automáticamente la suscripción vigente y aplicará la modalidad `MENSUAL` con cobro **$0** al salir.
4. **Consultar historial y recaudación:** Revisa las pestañas **"Historial de Estadías"** (con filtros por patente y modalidad) y **"Reporte de Recaudación"** (con desglose por modalidad y filtro opcional por rango de fechas).

## Datos de Ejemplo y Verificación Automática

El proyecto incluye el script `seed.py` en la raíz, el cual pobla la base de datos SQLite (`estacionamiento.db`) con vehículos, suscripciones y estadías históricas/activas, además de ejecutar por consola los casos mínimos de verificación del enunciado.

Para generar los datos de ejemplo:
```bash
python seed.py
```
Luego abre la interfaz gráfica con `python main.py` para visualizar los vehículos activos, el historial completo y el reporte de recaudación.
