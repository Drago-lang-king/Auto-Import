
from blueprintapp.app import db
from datetime import date


class Empleado(db.Model):
    __tablename__ = "empleados"

    id_empleado = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nombre = db.Column(db.String(50), nullable=False)
    apellido_paterno = db.Column(db.String(50), nullable=False)
    apellido_materno = db.Column(db.String(50), nullable=False)
    ci = db.Column(db.String(20), nullable=False)
    telefono = db.Column(db.String(15))
    direccion = db.Column(db.String(100))
    cargo = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    foto = db.Column(db.String(255))
    fecha_nacimiento = db.Column(db.Date)
    fecha_contratacion = db.Column(db.Date, default=date.today)
    area_trabajo = db.Column(db.String(50), nullable=False)
    estado = db.Column(db.String(20), nullable=False, default='Activo')
    observaciones = db.Column(db.Text)

    def __repr__(self):
        return f"<Empleado: {self.nombre} - {self.email}>"
