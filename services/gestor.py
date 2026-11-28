from datetime import datetime, timedelta
from models.database import SessionLocal, Vehiculo, Estadia, Suscripcion, Pago
from domain.modalidades import ModalidadCobro, CobroPorMinuto, CobroDiario, CobroMensual
from services.funcional import tiene_suscripcion_vigente, calcular_reporte_recaudacion

class GestorEstacionamiento:
    TARIFAS = {
        "MINUTO": 30,
        "DIARIA": 8000,
        "MENSUAL": 65000
    }

    def __init__(self):
        self.db = SessionLocal()

    def _obtener_estrategia_cobro(self, modalidad: str) -> ModalidadCobro:
        """Instancia la subclase correspondiente para aplicar polimorfismo."""
        estrategias = {
            "MINUTO": CobroPorMinuto(self.TARIFAS["MINUTO"]),
            "DIARIA": CobroDiario(self.TARIFAS["DIARIA"]),
            "MENSUAL": CobroMensual(self.TARIFAS["MENSUAL"]),
        }
        if modalidad not in estrategias:
            raise ValueError("Modalidad de cobro no válida.")
        return estrategias[modalidad]

    def registrar_vehiculo(self, patente: str, propietario: str, telefono: str):
        patente = patente.strip().upper()
        if not patente or not propietario.strip() or not telefono.strip():
            raise ValueError("Todos los campos del vehículo son obligatorios.")

        if self.db.query(Vehiculo).filter_by(patente=patente).first():
            raise ValueError(f"La patente {patente} ya está registrada.")

        try:
            nuevo = Vehiculo(patente=patente, propietario=propietario.strip(), telefono=telefono.strip())
            self.db.add(nuevo)
            self.db.commit()
            return nuevo
        except Exception as e:
            self.db.rollback()
            raise e

    def contratar_suscripcion(self, patente: str, fecha_inicio: datetime = None):
        patente = patente.strip().upper()
        vehiculo = self.db.query(Vehiculo).filter_by(patente=patente).first()
        if not vehiculo:
            raise ValueError("Vehículo no encontrado. Regístrelo primero.")

        inicio = fecha_inicio or datetime.now()
        fin = inicio + timedelta(days=30)

        for sub in vehiculo.suscripciones:
            if inicio < sub.fecha_fin and fin > sub.fecha_inicio:
                raise ValueError("El vehículo ya posee una suscripción que se superpone con ese período.")

        try:
            nueva_sub = Suscripcion(vehiculo_id=vehiculo.id, fecha_inicio=inicio, fecha_fin=fin)
            self.db.add(nueva_sub)
            self.db.flush()

            pago = Pago(
                suscripcion_id=nueva_sub.id,
                monto=int(self.TARIFAS["MENSUAL"]),
                modalidad="MENSUAL",
                fecha_pago=inicio
            )
            self.db.add(pago)
            self.db.commit()
        except Exception as e:
            self.db.rollback()
            raise e

    def registrar_ingreso(self, patente: str, modalidad_solicitada: str, fecha_ingreso: datetime = None):
        patente = patente.strip().upper()
        vehiculo = self.db.query(Vehiculo).filter_by(patente=patente).first()
        if not vehiculo:
            raise ValueError("Vehículo no encontrado.")

        activa = self.db.query(Estadia).filter_by(vehiculo_id=vehiculo.id, activa=True).first()
        if activa:
            raise ValueError(f"El vehículo {patente} ya se encuentra dentro del estacionamiento.")

        ingreso = fecha_ingreso or datetime.now()

        subs_datos = [{"inicio": s.fecha_inicio, "fin": s.fecha_fin} for s in vehiculo.suscripciones]
        if tiene_suscripcion_vigente(subs_datos, ingreso):
            modalidad_final = "MENSUAL"
        else:
            if modalidad_solicitada not in ("MINUTO", "DIARIA"):
                raise ValueError("Debe seleccionar modalidad MINUTO o DIARIA.")
            modalidad_final = modalidad_solicitada

        try:
            estadia = Estadia(
                vehiculo_id=vehiculo.id,
                fecha_ingreso=ingreso,
                modalidad=modalidad_final,
                activa=True
            )
            self.db.add(estadia)
            self.db.commit()
            return estadia
        except Exception as e:
            self.db.rollback()
            raise e

    def registrar_salida(self, patente: str, fecha_salida: datetime = None) -> int:
        patente = patente.strip().upper()
        vehiculo = self.db.query(Vehiculo).filter_by(patente=patente).first()
        if not vehiculo:
            raise ValueError("Vehículo no encontrado.")

        estadia = self.db.query(Estadia).filter_by(vehiculo_id=vehiculo.id, activa=True).first()
        if not estadia:
            raise ValueError(f"El vehículo {patente} no tiene una estadía activa.")

        salida = fecha_salida or datetime.now()

        estrategia = self._obtener_estrategia_cobro(estadia.modalidad)
        monto_a_pagar = estrategia.calcular_importe(estadia.fecha_ingreso, salida)

        try:
            estadia.fecha_salida = salida
            estadia.activa = False

            pago = Pago(
                estadia_id=estadia.id,
                monto=monto_a_pagar,
                modalidad=estadia.modalidad,
                fecha_pago=salida
            )
            self.db.add(pago)
            self.db.commit()
            return monto_a_pagar
        except Exception as e:
            self.db.rollback()
            raise e

    def obtener_recaudacion(self, fecha_inicio: datetime = None, fecha_fin: datetime = None) -> dict:
        pagos_bd = self.db.query(Pago).all()
        lista_pagos = [
            {"monto": p.monto, "modalidad": p.modalidad, "fecha_pago": p.fecha_pago}
            for p in pagos_bd
        ]
        return calcular_reporte_recaudacion(lista_pagos, fecha_inicio, fecha_fin)
