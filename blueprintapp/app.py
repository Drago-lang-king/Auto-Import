
import os
from flask import Flask, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate, upgrade
from flask_login import LoginManager

db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()


def create_app():
    app = Flask(__name__, template_folder='templates')

    app.config['SECRET_KEY'] = os.environ.get(
        'SECRET_KEY',
        'clave_importadora_2026'
    )

    # Conexion con SQLite
    basedir = os.path.abspath(
        os.path.dirname(os.path.dirname(__file__))
    )
    database_path = os.path.join(
        basedir, 'importadora_vehiculos.db'
    )

    app.config['SQLALCHEMY_DATABASE_URI'] = (
        'sqlite:///' + database_path.replace('\\', '/')
    )
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)

    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Debes iniciar sesión para acceder.'

    @login_manager.user_loader
    def load_user(user_id):
        from blueprintapp.usuarios.models import Usuario
        return db.session.get(Usuario, int(user_id))

    # Importar modelos
    from blueprintapp.roles.models import Rol
    from blueprintapp.usuarios.models import Usuario
    from blueprintapp.empleados.models import Empleado
    from blueprintapp.proveedores.models import Proveedor
    from blueprintapp.importaciones.models import Importacion
    from blueprintapp.vehiculos.models import Vehiculo
    from blueprintapp.clientes.models import Cliente
    from blueprintapp.ventas.models import Venta
    from blueprintapp.detalle_venta.models import DetalleVenta
    from blueprintapp.pagos.models import Pago

    # Importar rutas
    from blueprintapp.empleados.routes import bp_empleado
    from blueprintapp.roles.routes import bp_rol
    from blueprintapp.auth.routes import bp_auth
    from blueprintapp.dashboard.routes import bp_dashboard
    from blueprintapp.usuarios.routes import bp_usuario
    from blueprintapp.proveedores.routes import bp_proveedor
    from blueprintapp.importaciones.routes import bp_importacion
    from blueprintapp.vehiculos.routes import bp_vehiculo
    from blueprintapp.clientes.routes import bp_cliente
    from blueprintapp.ventas.routes import bp_venta
    from blueprintapp.pagos.routes import bp_pago
    from blueprintapp.reportes.routes import bp_reportes

    # Registrar blueprints
    app.register_blueprint(bp_empleado)
    app.register_blueprint(bp_rol)
    app.register_blueprint(bp_auth)
    app.register_blueprint(bp_dashboard)
    app.register_blueprint(bp_usuario)
    app.register_blueprint(bp_proveedor)
    app.register_blueprint(bp_importacion)
    app.register_blueprint(bp_vehiculo)
    app.register_blueprint(bp_cliente)
    app.register_blueprint(bp_venta)
    app.register_blueprint(bp_pago)
    app.register_blueprint(bp_reportes)

    @app.route('/')
    def inicio():
        return redirect(url_for('auth.login'))

    # Crear administrador si no existe
    with app.app_context():
        upgrade()

        admin_username = os.environ.get('ADMIN_USERNAME')
        admin_password = os.environ.get('ADMIN_PASSWORD')

        if admin_username and admin_password:
            rol = Rol.query.filter_by(
                nombre='Administrador'
            ).first()

            if not rol:
                rol = Rol(
                    nombre='Administrador',
                    descripcion='Administrador del sistema',
                    estado=True
                )
                db.session.add(rol)
                db.session.flush()

            admin = Usuario.query.filter_by(
                username=admin_username
            ).first()

            if not admin:
                admin = Usuario(
                    username=admin_username,
                    id_rol=rol.id_rol,
                    estado=True
                )
                admin.establecer_password(admin_password)
                db.session.add(admin)
                db.session.commit()

    return app
