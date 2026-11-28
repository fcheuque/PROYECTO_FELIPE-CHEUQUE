from abc import ABC, abstractmethod
from datetime import datetime
import math

class ModalidadCobro(ABC):
    def __init__(self, tarifa: float):
        self.tarifa = tarifa  

    @property
    def tarifa(self) -> float:
        return self.__tarifa

    @tarifa.setter
    def tarifa(self, valor: float):
        if valor is None or valor <= 0:
            raise ValueError("La tarifa debe ser un monto positivo mayor a 0.")
        self.__tarifa = float(valor)

    def _validar_fechas(self, ingreso: datetime, salida: datetime):
        if salida < ingreso:
            raise ValueError("La fecha de salida no puede ser anterior al ingreso.")

    @abstractmethod
    def calcular_importe(self, ingreso: datetime, salida: datetime) -> int:
        pass


class CobroPorMinuto(ModalidadCobro):
    def calcular_importe(self, ingreso: datetime, salida: datetime) -> int:
        self._validar_fechas(ingreso, salida)
        segundos = (salida - ingreso).total_seconds()
        minutos = max(1, math.ceil(segundos / 60))
        return int(minutos * self.tarifa)


class CobroDiario(ModalidadCobro):
    def calcular_importe(self, ingreso: datetime, salida: datetime) -> int:
        self._validar_fechas(ingreso, salida)
        segundos = (salida - ingreso).total_seconds()
        segundos_por_dia = 24 * 3600
        dias = max(1, math.ceil(segundos / segundos_por_dia))
        return int(dias * self.tarifa)


class CobroMensual(ModalidadCobro):
    def calcular_importe(self, ingreso: datetime, salida: datetime) -> int:
        self._validar_fechas(ingreso, salida)
        return 0
