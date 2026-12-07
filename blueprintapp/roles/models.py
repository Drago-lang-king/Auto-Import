
from blueprintapp.app import db


class Rol(db.Model):

    __tablename__ = 'roles'

    id_rol = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nombre = db.Column(db.String(30), nullable=False, unique=True)
    descripcion = db.Column(db.String(100))
    estado = db.Column(db.Boolean, nullable=False, default=True)

    def __repr__(self):
        return f'<Rol {self.nombre}>'
