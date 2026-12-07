from blueprintapp.app import db

class Proveedor(db.Model):
    __tablename__ = 'proveedores'

    id_proveedor = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nombre_empresa = db.Column(db.String(100), nullable=False)
    pais = db.Column(db.String(50), nullable=False)
    telefono = db.Column(db.String(15))
    correo = db.Column(db.String(100))
    direccion = db.Column(db.String(150))
    estado = db.Column(db.Boolean, nullable=False, default=True)