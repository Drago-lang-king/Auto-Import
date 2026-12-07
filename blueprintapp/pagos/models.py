from blueprintapp.app import db

class Pago(db.Model):
    __tablename__ = 'pagos'

    id_pago = db.Column(db.Integer, primary_key=True, autoincrement=True)
    fecha_pago = db.Column(db.Date, nullable=False)
    monto = db.Column(db.Numeric(12,2), nullable=False)
    metodo_pago = db.Column(db.String(30), nullable=False)
    referencia = db.Column(db.String(50))
    id_venta = db.Column(db.Integer, db.ForeignKey('ventas.id_venta'), nullable=False)

    venta = db.relationship('Venta', backref='pagos')