from blueprintapp.app import db

class DetalleVenta(db.Model):
    __tablename__ = 'detalle_venta'

    id_detalle = db.Column(db.Integer, primary_key=True, autoincrement=True)
    id_venta = db.Column(db.Integer, db.ForeignKey('ventas.id_venta'), nullable=False)
    id_vehiculo = db.Column(db.Integer, db.ForeignKey('vehiculos.id_vehiculo'), nullable=False, unique=True)
    precio_venta = db.Column(db.Numeric(12,2), nullable=False)

    venta = db.relationship('Venta', backref='detalles')
    vehiculo = db.relationship('Vehiculo', backref='detalles_venta')