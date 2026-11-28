from functools import reduce
from datetime import datetime
from typing import List, Dict, Any

def tiene_suscripcion_vigente(suscripciones: List[Dict[str, datetime]], fecha_referencia: datetime) -> bool:
    vigentes = list(filter(
        lambda s: s["inicio"] <= fecha_referencia < s["fin"],
        suscripciones
    ))
    return len(vigentes) > 0


def calcular_reporte_recaudacion(
    pagos: List[Dict[str, Any]], 
    fecha_inicio: datetime = None, 
    fecha_fin: datetime = None
) -> Dict[str, int]:
    pagos_filtrados = list(filter(
        lambda p: (fecha_inicio is None or p["fecha_pago"] >= fecha_inicio) and
                  (fecha_fin is None or p["fecha_pago"] <= fecha_fin),
        pagos
    ))

    def sumar_por_modalidad(modalidad: str) -> int:
        filtrados = filter(lambda p: p["modalidad"] == modalidad, pagos_filtrados)
        montos = map(lambda p: p["monto"], filtrados)
        return reduce(lambda acc, m: acc + m, montos, 0)

    total_minuto = sumar_por_modalidad("MINUTO")
    total_diaria = sumar_por_modalidad("DIARIA")
    total_mensual = sumar_por_modalidad("MENSUAL")

    todos_los_montos = map(lambda p: p["monto"], pagos_filtrados)
    total_general = reduce(lambda acc, m: acc + m, todos_los_montos, 0)

    return {
        "MINUTO": total_minuto,
        "DIARIA": total_diaria,
        "MENSUAL": total_mensual,
        "TOTAL": total_general
    }


def formatear_historial_tabla(registros: List[Dict[str, Any]], filtro_patente: str = "") -> List[tuple]:
    patente_norm = filtro_patente.strip().upper()
    filtrados = filter(
        lambda r: patente_norm in r["patente"].upper(),
        registros
    )
    return list(map(
        lambda r: (
            r["patente"],
            r["modalidad"],
            r["ingreso"].strftime("%Y-%m-%d %H:%M"),
            r["salida"].strftime("%Y-%m-%d %H:%M") if r["salida"] else "En curso",
            f"${r['monto']:,}".replace(",", ".")
        ),
        filtrados
    ))
