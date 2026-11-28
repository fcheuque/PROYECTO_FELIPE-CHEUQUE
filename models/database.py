from sqlalchemy import create_engine, Column, Integer, String, DateTime, ForeignKey, Boolean
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

Base = declarative_base()

class Vehiculo(Base):
    __tablename__ = 'vehiculos'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    patente = Column(String(10), unique=True, nullable=False)
    propietario = Column(String(100), nullable=False)
    telefono = Column(String(20), nullable=False)

    estadias = relationship("Estadia", back_populates="vehiculo")
    suscripciones = relationship("Suscripcion", back_populates="vehiculo")


class Estadia(Base):
    __tablename__ = 'estadias'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    vehiculo_id = Column(Integer, ForeignKey('vehiculos.id'), nullable=False)
    fecha_ingreso = Column(DateTime, nullable=False)
    fecha_salida = Column(DateTime, nullable=True)
    modalidad = Column(String(20), nullable=False) 
    activa = Column(Boolean, default=True, nullable=False)

    vehiculo = relationship("Vehiculo", back_populates="estadias")
    pago = relationship("Pago", uselist=False, back_populates="estadia")


class Suscripcion(Base):
    __tablename__ = 'suscripciones'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    vehiculo_id = Column(Integer, ForeignKey('vehiculos.id'), nullable=False)
    fecha_inicio = Column(DateTime, nullable=False)
    fecha_fin = Column(DateTime, nullable=False)

    vehiculo = relationship("Vehiculo", back_populates="suscripciones")
    pago = relationship("Pago", uselist=False, back_populates="suscripcion")


class Pago(Base):
    __tablename__ = 'pagos'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    estadia_id = Column(Integer, ForeignKey('estadias.id'), nullable=True)
    suscripcion_id = Column(Integer, ForeignKey('suscripciones.id'), nullable=True)
    monto = Column(Integer, nullable=False)
    modalidad = Column(String(20), nullable=False) 
    fecha_pago = Column(DateTime, nullable=False)

    estadia = relationship("Estadia", back_populates="pago")
    suscripcion = relationship("Suscripcion", back_populates="pago")


engine = create_engine('sqlite:///estacionamiento.db', echo=False)
SessionLocal = sessionmaker(bind=engine)

def inicializar_bd():
    Base.metadata.create_all(engine)
