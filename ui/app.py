import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from models.database import Vehiculo, Estadia
from services.gestor import GestorEstacionamiento
from services.funcional import formatear_historial_tabla


class EstacionamientoApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Gestión y Cobro de Estacionamiento - UCT")
        self.root.geometry("880x580")
        self.gestor = GestorEstacionamiento()

        self._crear_widgets()
        self._actualizar_todo()

    def _crear_widgets(self):
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

        self.tab_operaciones = ttk.Frame(self.notebook)
        self.tab_vehiculos = ttk.Frame(self.notebook)
        self.tab_historial = ttk.Frame(self.notebook)
        self.tab_reportes = ttk.Frame(self.notebook)

        self.notebook.add(self.tab_operaciones, text="Ingresos y Salidas")
        self.notebook.add(self.tab_vehiculos, text="Vehículos y Suscripciones")
        self.notebook.add(self.tab_historial, text="Historial de Estadías")
        self.notebook.add(self.tab_reportes, text="Reporte de Recaudación")

        self._construir_tab_operaciones()
        self._construir_tab_vehiculos()
        self._construir_tab_historial()
        self._construir_tab_reportes()


    def _construir_tab_operaciones(self):
        frame_sup = ttk.Frame(self.tab_operaciones)
        frame_sup.pack(fill="x", padx=10, pady=10)

        lf_ingreso = ttk.LabelFrame(frame_sup, text="Registrar Ingreso")
        lf_ingreso.pack(side="left", fill="both", expand=True, padx=5)

        ttk.Label(lf_ingreso, text="Patente:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.ent_ing_patente = ttk.Entry(lf_ingreso)
        self.ent_ing_patente.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(lf_ingreso, text="Modalidad:").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.cmb_modalidad = ttk.Combobox(lf_ingreso, values=["MINUTO", "DIARIA"], state="readonly")
        self.cmb_modalidad.set("MINUTO")
        self.cmb_modalidad.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(lf_ingreso, text="Fecha/Hora (Opcional):").grid(row=2, column=0, padx=5, pady=5, sticky="w")
        self.ent_ing_fecha = ttk.Entry(lf_ingreso)
        self.ent_ing_fecha.grid(row=2, column=1, padx=5, pady=5)
        ttk.Label(lf_ingreso, text="Ej: 2026-11-28 14:30", font=("Arial", 8)).grid(row=3, column=1, sticky="w", padx=5)

        ttk.Button(lf_ingreso, text="Registrar Ingreso", command=self._accion_ingreso).grid(row=4, column=0, columnspan=2, pady=10)

        lf_salida = ttk.LabelFrame(frame_sup, text="Registrar Salida y Cobro")
        lf_salida.pack(side="right", fill="both", expand=True, padx=5)

        ttk.Label(lf_salida, text="Patente:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.ent_sal_patente = ttk.Entry(lf_salida)
        self.ent_sal_patente.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(lf_salida, text="Fecha/Hora (Opcional):").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.ent_sal_fecha = ttk.Entry(lf_salida)
        self.ent_sal_fecha.grid(row=1, column=1, padx=5, pady=5)
        ttk.Label(lf_salida, text="Ej: 2026-11-28 16:45", font=("Arial", 8)).grid(row=2, column=1, sticky="w", padx=5)

        ttk.Button(lf_salida, text="Registrar Salida", command=self._accion_salida).grid(row=4, column=0, columnspan=2, pady=10)

        lf_activos = ttk.LabelFrame(self.tab_operaciones, text="Vehículos Actualmente en el Estacionamiento")
        lf_activos.pack(fill="both", expand=True, padx=10, pady=5)

        cols = ("Patente", "Hora Ingreso", "Modalidad Aplicada")
        self.tree_activos = ttk.Treeview(lf_activos, columns=cols, show="headings", height=10)
        for col in cols:
            self.tree_activos.heading(col, text=col)
            self.tree_activos.column(col, anchor="center")
        self.tree_activos.pack(fill="both", expand=True, padx=5, pady=5)


    def _construir_tab_vehiculos(self):
        frame_forms = ttk.Frame(self.tab_vehiculos)
        frame_forms.pack(fill="x", padx=10, pady=10)

        lf_veh = ttk.LabelFrame(frame_forms, text="Registrar Nuevo Vehículo")
        lf_veh.pack(side="left", fill="both", expand=True, padx=5)

        ttk.Label(lf_veh, text="Patente:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.ent_veh_patente = ttk.Entry(lf_veh)
        self.ent_veh_patente.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(lf_veh, text="Propietario:").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.ent_veh_prop = ttk.Entry(lf_veh)
        self.ent_veh_prop.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(lf_veh, text="Teléfono:").grid(row=2, column=0, padx=5, pady=5, sticky="w")
        self.ent_veh_tel = ttk.Entry(lf_veh)
        self.ent_veh_tel.grid(row=2, column=1, padx=5, pady=5)

        ttk.Button(lf_veh, text="Guardar Vehículo", command=self._accion_registrar_vehiculo).grid(row=3, column=0, columnspan=2, pady=10)

        lf_sub = ttk.LabelFrame(frame_forms, text="Contratar Suscripción Mensual (30 días)")
        lf_sub.pack(side="right", fill="both", expand=True, padx=5)

        ttk.Label(lf_sub, text="Patente:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.ent_sub_patente = ttk.Entry(lf_sub)
        self.ent_sub_patente.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(lf_sub, text="Inicio (Opcional):").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.ent_sub_fecha = ttk.Entry(lf_sub)
        self.ent_sub_fecha.grid(row=1, column=1, padx=5, pady=5)
        ttk.Label(lf_sub, text="Ej: 2026-11-28 09:00", font=("Arial", 8)).grid(row=2, column=1, sticky="w", padx=5)

        ttk.Button(lf_sub, text="Contratar Suscripción", command=self._accion_suscripcion).grid(row=3, column=0, columnspan=2, pady=10)

        lf_lista = ttk.LabelFrame(self.tab_vehiculos, text="Vehículos Registrados")
        lf_lista.pack(fill="both", expand=True, padx=10, pady=5)

        cols = ("Patente", "Propietario", "Teléfono")
        self.tree_vehiculos = ttk.Treeview(lf_lista, columns=cols, show="headings", height=10)
        for col in cols:
            self.tree_vehiculos.heading(col, text=col)
            self.tree_vehiculos.column(col, anchor="center")
        self.tree_vehiculos.pack(fill="both", expand=True, padx=5, pady=5)


    def _construir_tab_historial(self):
        frame_filtro = ttk.Frame(self.tab_historial)
        frame_filtro.pack(fill="x", padx=10, pady=10)

        ttk.Label(frame_filtro, text="Buscar por Patente:").pack(side="left", padx=5)
        self.ent_filtro_patente = ttk.Entry(frame_filtro)
        self.ent_filtro_patente.pack(side="left", padx=5)

        ttk.Label(frame_filtro, text="Modalidad:").pack(side="left", padx=5)
        self.cmb_filtro_mod = ttk.Combobox(frame_filtro, values=["TODAS", "MINUTO", "DIARIA", "MENSUAL"], state="readonly")
        self.cmb_filtro_mod.set("TODAS")
        self.cmb_filtro_mod.pack(side="left", padx=5)

        ttk.Button(frame_filtro, text="Filtrar", command=self._cargar_historial).pack(side="left", padx=10)

        cols = ("Patente", "Modalidad", "Ingreso", "Salida", "Monto Pagado")
        self.tree_historial = ttk.Treeview(self.tab_historial, columns=cols, show="headings")
        for col in cols:
            self.tree_historial.heading(col, text=col)
            self.tree_historial.column(col, anchor="center")
        self.tree_historial.pack(fill="both", expand=True, padx=10, pady=5)

    def _construir_tab_reportes(self):
        frame_rep = ttk.LabelFrame(self.tab_reportes, text="Filtro por Período (Opcional)")
        frame_rep.pack(fill="x", padx=10, pady=10)

        ttk.Label(frame_rep, text="Desde (YYYY-MM-DD):").pack(side="left", padx=5, pady=10)
        self.ent_rep_inicio = ttk.Entry(frame_rep)
        self.ent_rep_inicio.pack(side="left", padx=5)

        ttk.Label(frame_rep, text="Hasta (YYYY-MM-DD):").pack(side="left", padx=5)
        self.ent_rep_fin = ttk.Entry(frame_rep)
        self.ent_rep_fin.pack(side="left", padx=5)

        ttk.Button(frame_rep, text="Calcular Recaudación", command=self._actualizar_reportes).pack(side="left", padx=10)

        self.lbl_resumen = ttk.Label(self.tab_reportes, text="", font=("Arial", 13), justify="left")
        self.lbl_resumen.pack(padx=20, pady=20, anchor="w")

    def _parsear_fecha(self, texto: str, solo_dia: bool = False):
        texto = texto.strip()
        if not texto:
            return None
        try:
            fmt = "%Y-%m-%d" if solo_dia else "%Y-%m-%d %H:%M"
            return datetime.strptime(texto, fmt)
        except ValueError:
            formato_esperado = "YYYY-MM-DD" if solo_dia else "YYYY-MM-DD HH:MM"
            raise ValueError(f"Formato de fecha inválido. Use {formato_esperado}")

    def _accion_registrar_vehiculo(self):
        try:
            self.gestor.registrar_vehiculo(
                self.ent_veh_patente.get(),
                self.ent_veh_prop.get(),
                self.ent_veh_tel.get()
            )
            messagebox.showinfo("Éxito", "Vehículo registrado correctamente.")
            self.ent_veh_patente.delete(0, tk.END)
            self.ent_veh_prop.delete(0, tk.END)
            self.ent_veh_tel.delete(0, tk.END)
            self._actualizar_todo()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def _accion_suscripcion(self):
        try:
            fecha = self._parsear_fecha(self.ent_sub_fecha.get())
            self.gestor.contratar_suscripcion(self.ent_sub_patente.get(), fecha)
            messagebox.showinfo("Éxito", "Suscripción mensual contratada y pago registrado.")
            self.ent_sub_patente.delete(0, tk.END)
            self.ent_sub_fecha.delete(0, tk.END)
            self._actualizar_todo()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def _accion_ingreso(self):
        try:
            fecha = self._parsear_fecha(self.ent_ing_fecha.get())
            estadia = self.gestor.registrar_ingreso(
                self.ent_ing_patente.get(),
                self.cmb_modalidad.get(),
                fecha
            )
            messagebox.showinfo("Ingreso Registrado", f"Vehículo ingresó bajo modalidad: {estadia.modalidad}")
            self.ent_ing_patente.delete(0, tk.END)
            self.ent_ing_fecha.delete(0, tk.END)
            self._actualizar_todo()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def _accion_salida(self):
        try:
            fecha = self._parsear_fecha(self.ent_sal_fecha.get())
            monto = self.gestor.registrar_salida(self.ent_sal_patente.get(), fecha)
            messagebox.showinfo("Salida Registrada", f"Estadía finalizada.\nMonto cobrado: ${monto:,}".replace(",", "."))
            self.ent_sal_patente.delete(0, tk.END)
            self.ent_sal_fecha.delete(0, tk.END)
            self._actualizar_todo()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def _actualizar_todo(self):
        for item in self.tree_vehiculos.get_children():
            self.tree_vehiculos.delete(item)
        for v in self.gestor.db.query(Vehiculo).all():
            self.tree_vehiculos.insert("", tk.END, values=(v.patente, v.propietario, v.telefono))

        for item in self.tree_activos.get_children():
            self.tree_activos.delete(item)
        activas = self.gestor.db.query(Estadia).filter_by(activa=True).all()
        for e in activas:
            self.tree_activos.insert("", tk.END, values=(
                e.vehiculo.patente,
                e.fecha_ingreso.strftime("%Y-%m-%d %H:%M"),
                e.modalidad
            ))

        self._cargar_historial()
        self._actualizar_reportes()

    def _cargar_historial(self):
        for item in self.tree_historial.get_children():
            self.tree_historial.delete(item)

        mod_filtro = self.cmb_filtro_mod.get()
        estadias = self.gestor.db.query(Estadia).all()
        registros = []
        for e in estadias:
            if mod_filtro != "TODAS" and e.modalidad != mod_filtro:
                continue
            registros.append({
                "patente": e.vehiculo.patente,
                "modalidad": e.modalidad,
                "ingreso": e.fecha_ingreso,
                "salida": e.fecha_salida,
                "monto": e.pago.monto if e.pago else 0
            })

        filas = formatear_historial_tabla(registros, self.ent_filtro_patente.get())
        for fila in filas:
            self.tree_historial.insert("", tk.END, values=fila)

    def _actualizar_reportes(self):
        try:
            f_ini = self._parsear_fecha(self.ent_rep_inicio.get(), solo_dia=True)
            f_fin = self._parsear_fecha(self.ent_rep_fin.get(), solo_dia=True)
            if f_fin:
                f_fin = f_fin.replace(hour=23, minute=59, second=59)

            totales = self.gestor.obtener_recaudacion(f_ini, f_fin)
            texto = (
                f"Recaudación por Minuto:   ${totales['MINUTO']:,}\n"
                f"Recaudación Diaria:       ${totales['DIARIA']:,}\n"
                f"Recaudación Mensual:      ${totales['MENSUAL']:,}\n"
                f"-----------------------------------------\n"
                f"TOTAL RECAUDADO:          ${totales['TOTAL']:,}"
            ).replace(",", ".")
            self.lbl_resumen.config(text=texto)
        except Exception as e:
            messagebox.showerror("Error en fechas", str(e))
