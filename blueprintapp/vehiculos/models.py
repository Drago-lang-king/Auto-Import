from blueprintapp.app import db
from blueprintapp.importaciones.models import Importacion

class Vehiculo(db.Model):
    __tablename__ = 'vehiculos'

    id_vehiculo = db.Column(db.Integer, primary_key=True, autoincrement=True)
    marca = db.Column(db.String(50), nullable=False)
    modelo = db.Column(db.String(50), nullable=False)
    anio = db.Column(db.Integer, nullable=False)
    color = db.Column(db.String(30))
    numero_chasis = db.Column(db.String(50), unique=True, nullable=False)
    precio_compra = db.Column(db.Numeric(12,2), nullable=False)
    precio_venta = db.Column(db.Numeric(12,2), nullable=False)
    estado = db.Column(db.String(20), nullable=False, default='Disponible')
    imagen = db.Column(db.String(255), nullable=True)
    id_importacion = db.Column(db.Integer, db.ForeignKey('importaciones.id_importacion'), nullable=False)

    importacion = db.relationship('Importacion', backref='vehiculos')