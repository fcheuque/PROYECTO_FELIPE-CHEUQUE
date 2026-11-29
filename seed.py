from datetime import datetime, timedelta
from models.database import inicializar_bd
from services.gestor import GestorEstacionamiento


def generar_datos_ejemplo():
    inicializar_bd()
    gestor = GestorEstacionamiento()

    print("=== INICIANDO CARGA DE DATOS DE EJEMPLO Y VERIFICACIÓN ===\n")

    vehiculos = [
        ("ABCD12", "Camila Soto", "+56911112222"),
        ("EFGH34", "Matías Rojas", "+56933334444"),
        ("IJKL56", "Valentina Muñoz", "+56955556666"),
        ("MNOP78", "Diego Silva", "+56977778888"),
    ]

    for patente, prop, tel in vehiculos:
        try:
            gestor.registrar_vehiculo(patente, prop, tel)
            print(f"[OK] Vehículo registrado: {patente} ({prop})")
        except ValueError as e:
            print(f"[INFO] {e}")

    t_ing_1 = datetime(2026, 11, 20, 10, 0, 0)
    t_sal_1 = datetime(2026, 11, 20, 10, 1, 10)
    gestor.registrar_ingreso("ABCD12", "MINUTO", t_ing_1)
    monto_1 = gestor.registrar_salida("ABCD12", t_sal_1)
    print(f"\n[Caso 1 y 2] Estadía 1m 10s (ABCD12) -> Cobrado: ${monto_1} (Esperado: $60)")

    t_ing_2 = datetime(2026, 11, 21, 9, 0, 0)
    t_sal_2 = datetime(2026, 11, 22, 9, 0, 0)
    gestor.registrar_ingreso("EFGH34", "DIARIA", t_ing_2)
    monto_2 = gestor.registrar_salida("EFGH34", t_sal_2)
    print(f"[Caso 3a] Estadía exacta 24h (EFGH34) -> Cobrado: ${monto_2} (Esperado: $8.000)")

    t_ing_3 = datetime(2026, 11, 23, 9, 0, 0)
    t_sal_3 = datetime(2026, 11, 24, 9, 1, 0)
    gestor.registrar_ingreso("EFGH34", "DIARIA", t_ing_3)
    monto_3 = gestor.registrar_salida("EFGH34", t_sal_3)
    print(f"[Caso 3b] Estadía 24h 1m (EFGH34) -> Cobrado: ${monto_3} (Esperado: $16.000)")

    t_sub_ini = datetime(2026, 11, 1, 8, 0, 0)  # Vence el 2026-12-01 08:00:00
    gestor.contratar_suscripcion("IJKL56", t_sub_ini)
    # Entra mientras está vigente (Nov 30) y sale cuando ya venció (Dic 2) -> sigue cubierta
    gestor.registrar_ingreso("IJKL56", "MINUTO", datetime(2026, 11, 30, 18, 0, 0))
    monto_4 = gestor.registrar_salida("IJKL56", datetime(2026, 12, 2, 10, 0, 0))
    print(f"[Caso 4] Estadía iniciada en vigencia mensual (IJKL56) -> Cobrado al salir: ${monto_4} (Esperado: $0)")

    estadia_post_vencimiento = gestor.registrar_ingreso("IJKL56", "MINUTO", datetime(2026, 12, 5, 12, 0, 0))
    print(f"[Caso 5] Nuevo ingreso con suscripción vencida (IJKL56) -> Modalidad asignada: {estadia_post_vencimiento.modalidad} (Esperado: MINUTO)")

    try:
        gestor.registrar_ingreso("IJKL56", "DIARIA", datetime(2026, 12, 5, 12, 15, 0))
    except ValueError as e:
        print(f"[Caso 6] Bloqueo de doble ingreso simultáneo (IJKL56) -> OK ({e})")

    gestor.registrar_ingreso("MNOP78", "DIARIA", datetime(2026, 11, 28, 14, 30, 0))
    print("[INFO] Vehículo MNOP78 ingresado y dejado activo en el estacionamiento.")

    recaudacion = gestor.obtener_recaudacion()
    print("\n=== RESUMEN DE RECAUDACIÓN GENERADA ===")
    print(f"Por Minuto: ${recaudacion['MINUTO']:,}".replace(",", "."))
    print(f"Diaria:     ${recaudacion['DIARIA']:,}".replace(",", "."))
    print(f"Mensual:    ${recaudacion['MENSUAL']:,}".replace(",", "."))
    print(f"TOTAL:      ${recaudacion['TOTAL']:,}".replace(",", "."))
    print("\n=== DATOS CARGADOS EXITOSAMENTE. EJECUTE 'python main.py' PARA VERLOS EN LA INTERFAZ ===")


if __name__ == "__main__":
    generar_datos_ejemplo()
