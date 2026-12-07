from blueprintapp.app import db

class Cliente(db.Model):
    __tablename__ = 'clientes'

    id_cliente = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nombre = db.Column(db.String(50), nullable=False)
    apellido = db.Column(db.String(50), nullable=False)
    ci = db.Column(db.String(20), nullable=False, unique=True)
    telefono = db.Column(db.String(15))
    correo = db.Column(db.String(100))
    direccion = db.Column(db.String(100))