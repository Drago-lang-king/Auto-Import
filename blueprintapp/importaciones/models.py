from blueprintapp.app import db

class Importacion(db.Model):
    __tablename__ = 'importaciones'

    id_importacion = db.Column(db.Integer, primary_key=True, autoincrement=True)
    fecha_importacion = db.Column(db.Date, nullable=False)
    pais_origen = db.Column(db.String(50), nullable=False)
    costo_total = db.Column(db.Numeric(12,2), nullable=False)
    estado = db.Column(db.String(20), nullable=False)
    id_proveedor = db.Column(db.Integer, db.ForeignKey('proveedores.id_proveedor'), nullable=False)

    proveedor = db.relationship('Proveedor', backref='importaciones')