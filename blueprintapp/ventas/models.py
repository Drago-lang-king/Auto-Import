from blueprintapp.app import db

class Venta(db.Model):
    __tablename__ = 'ventas'

    id_venta = db.Column(db.Integer, primary_key=True, autoincrement=True)
    fecha_venta = db.Column(db.Date, nullable=False)
    total = db.Column(db.Numeric(12,2), nullable=False)
    estado = db.Column(db.String(20), nullable=False, default='Pendiente')
    id_cliente = db.Column(db.Integer, db.ForeignKey('clientes.id_cliente'), nullable=False)
    id_empleado = db.Column(db.Integer, db.ForeignKey('empleados.id_empleado'), nullable=False)

    cliente = db.relationship('Cliente', backref='ventas')
    empleado = db.relationship('Empleado', backref='ventas')