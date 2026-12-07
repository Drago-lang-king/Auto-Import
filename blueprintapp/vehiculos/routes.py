import os
from datetime import datetime
from decimal import Decimal, InvalidOperation

from flask import Blueprint, render_template, request, redirect, url_for, flash, abort, current_app
from flask_login import login_required, current_user
from sqlalchemy import or_
from werkzeug.utils import secure_filename

from blueprintapp.app import db
from .models import Vehiculo
from blueprintapp.importaciones.models import Importacion


bp_vehiculo = Blueprint('bp_vehiculo', __name__, url_prefix='/vehiculos', template_folder='templates')

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'webp'}


def administrador_requerido():
    if not current_user.rol or current_user.rol.nombre.lower() != 'administrador':
        abort(403)


def empleado_o_administrador_requerido():
    if not current_user.rol or current_user.rol.nombre.lower() not in ['administrador', 'empleado', 'vendedor']:
        abort(403)


def extension_permitida(nombre):
    return '.' in nombre and nombre.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def guardar_imagen(archivo):
    if not archivo or not archivo.filename:
        return None

    if not extension_permitida(archivo.filename):
        raise ValueError('Formato no permitido. Utiliza JPG, JPEG, PNG o WEBP.')

    carpeta = os.path.join(current_app.root_path, 'static', 'uploads', 'vehiculos')
    os.makedirs(carpeta, exist_ok=True)

    extension = secure_filename(archivo.filename).rsplit('.', 1)[1].lower()
    nombre = f'vehiculo_{datetime.now().strftime("%Y%m%d%H%M%S%f")}.{extension}'
    ruta = os.path.join(carpeta, nombre)

    archivo.save(ruta)
    return f'uploads/vehiculos/{nombre}'


def eliminar_imagen(ruta_imagen):
    if not ruta_imagen:
        return

    ruta = os.path.join(current_app.root_path, 'static', ruta_imagen)

    if os.path.isfile(ruta):
        os.remove(ruta)


@bp_vehiculo.route('/')
@login_required
def index():
    empleado_o_administrador_requerido()

    busqueda = request.args.get('buscar', '').strip()
    estado = request.args.get('estado', '').strip()
    consulta = Vehiculo.query

    if busqueda:
        consulta = consulta.filter(or_(
            Vehiculo.marca.ilike(f'%{busqueda}%'),
            Vehiculo.modelo.ilike(f'%{busqueda}%'),
            Vehiculo.numero_chasis.ilike(f'%{busqueda}%')
        ))

    if estado:
        consulta = consulta.filter_by(estado=estado)

    vehiculos = consulta.order_by(Vehiculo.id_vehiculo.desc()).all()

    return render_template(
        'vehiculos/index.html',
        vehiculos=vehiculos,
        busqueda=busqueda,
        estado=estado,
        total_vehiculos=Vehiculo.query.count(),
        disponibles=Vehiculo.query.filter_by(estado='Disponible').count(),
        vendidos=Vehiculo.query.filter_by(estado='Vendido').count(),
        reservados=Vehiculo.query.filter_by(estado='Reservado').count()
    )


@bp_vehiculo.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    administrador_requerido()
    importaciones = Importacion.query.order_by(Importacion.id_importacion.desc()).all()

    if request.method == 'POST':
        imagen = None

        try:
            marca = request.form.get('marca', '').strip()
            modelo = request.form.get('modelo', '').strip()
            anio = int(request.form.get('anio', '0'))
            color = request.form.get('color', '').strip()
            numero_chasis = request.form.get('numero_chasis', '').strip()
            precio_compra = Decimal(request.form.get('precio_compra', '0'))
            precio_venta = Decimal(request.form.get('precio_venta', '0'))
            id_importacion = int(request.form.get('id_importacion', '0'))

            if not marca or not modelo or not numero_chasis:
                raise ValueError('Completa los campos obligatorios.')

            if anio < 1886 or anio > datetime.now().year + 1:
                raise ValueError('El año del vehículo no es válido.')

            if precio_compra <= 0 or precio_venta <= 0:
                raise ValueError('Los precios deben ser mayores a cero.')

            if precio_venta < precio_compra:
                raise ValueError('El precio de venta no puede ser menor al precio de compra.')

            if Vehiculo.query.filter_by(numero_chasis=numero_chasis).first():
                raise ValueError('Ya existe un vehículo con ese número de chasis.')

            importacion = db.session.get(Importacion, id_importacion)

            if not importacion:
                raise ValueError('Selecciona una importación válida.')

            imagen = guardar_imagen(request.files.get('imagen'))

            vehiculo = Vehiculo(
                marca=marca,
                modelo=modelo,
                anio=anio,
                color=color or None,
                numero_chasis=numero_chasis,
                precio_compra=precio_compra,
                precio_venta=precio_venta,
                estado='Disponible',
                id_importacion=id_importacion,
                imagen=imagen
            )

            db.session.add(vehiculo)
            db.session.commit()

            flash('Vehículo registrado correctamente.', 'success')
            return redirect(url_for('bp_vehiculo.index'))

        except (ValueError, InvalidOperation) as e:
            db.session.rollback()
            if imagen:
                eliminar_imagen(imagen)
            flash(str(e), 'danger')

        except Exception:
            db.session.rollback()
            if imagen:
                eliminar_imagen(imagen)
            flash('Ocurrió un error al registrar el vehículo.', 'danger')

    return render_template('vehiculos/create.html', importaciones=importaciones)


@bp_vehiculo.route('/view/<int:id>')
@login_required
def view(id):
    empleado_o_administrador_requerido()
    vehiculo = db.session.get(Vehiculo, id)

    if not vehiculo:
        abort(404)

    return render_template('vehiculos/view.html', vehiculo=vehiculo)


@bp_vehiculo.route('/update/<int:id>', methods=['GET', 'POST'])
@login_required
def update(id):
    administrador_requerido()
    vehiculo = db.session.get(Vehiculo, id)

    if not vehiculo:
        abort(404)

    if vehiculo.estado == 'Vendido':
        flash('No se puede editar un vehículo vendido.', 'warning')
        return redirect(url_for('bp_vehiculo.index'))

    importaciones = Importacion.query.order_by(Importacion.id_importacion.desc()).all()

    if request.method == 'POST':
        nueva_imagen = None

        try:
            marca = request.form.get('marca', '').strip()
            modelo = request.form.get('modelo', '').strip()
            anio = int(request.form.get('anio', '0'))
            color = request.form.get('color', '').strip()
            numero_chasis = request.form.get('numero_chasis', '').strip()
            precio_compra = Decimal(request.form.get('precio_compra', '0'))
            precio_venta = Decimal(request.form.get('precio_venta', '0'))
            id_importacion = int(request.form.get('id_importacion', '0'))

            if not marca or not modelo or not numero_chasis:
                raise ValueError('Completa los campos obligatorios.')

            if anio < 1886 or anio > datetime.now().year + 1:
                raise ValueError('El año del vehículo no es válido.')

            if precio_compra <= 0 or precio_venta <= 0:
                raise ValueError('Los precios deben ser mayores a cero.')

            if precio_venta < precio_compra:
                raise ValueError('El precio de venta no puede ser menor al precio de compra.')

            existente = Vehiculo.query.filter(
                Vehiculo.numero_chasis == numero_chasis,
                Vehiculo.id_vehiculo != id
            ).first()

            if existente:
                raise ValueError('Ese número de chasis ya pertenece a otro vehículo.')

            importacion = db.session.get(Importacion, id_importacion)

            if not importacion:
                raise ValueError('Selecciona una importación válida.')

            archivo = request.files.get('imagen')

            if archivo and archivo.filename:
                nueva_imagen = guardar_imagen(archivo)

            imagen_anterior = vehiculo.imagen

            vehiculo.marca = marca
            vehiculo.modelo = modelo
            vehiculo.anio = anio
            vehiculo.color = color or None
            vehiculo.numero_chasis = numero_chasis
            vehiculo.precio_compra = precio_compra
            vehiculo.precio_venta = precio_venta
            vehiculo.id_importacion = id_importacion

            if nueva_imagen:
                vehiculo.imagen = nueva_imagen

            db.session.commit()

            if nueva_imagen and imagen_anterior:
                eliminar_imagen(imagen_anterior)

            flash('Vehículo actualizado correctamente.', 'success')
            return redirect(url_for('bp_vehiculo.index'))

        except (ValueError, InvalidOperation) as e:
            db.session.rollback()
            if nueva_imagen:
                eliminar_imagen(nueva_imagen)
            flash(str(e), 'danger')

        except Exception:
            db.session.rollback()
            if nueva_imagen:
                eliminar_imagen(nueva_imagen)
            flash('Ocurrió un error al actualizar el vehículo.', 'danger')

    return render_template('vehiculos/update.html', vehiculo=vehiculo, importaciones=importaciones)


@bp_vehiculo.route('/cambiar_estado/<int:id>', methods=['POST'])
@login_required
def cambiar_estado(id):
    administrador_requerido()
    vehiculo = db.session.get(Vehiculo, id)

    if not vehiculo:
        abort(404)

    nuevo_estado = request.form.get('estado', '').strip()

    if nuevo_estado not in ['Disponible', 'Reservado', 'Vendido']:
        flash('Estado no válido.', 'danger')
        return redirect(url_for('bp_vehiculo.index'))

    if vehiculo.estado == 'Vendido':
        flash('No se puede modificar el estado de un vehículo vendido desde esta opción.', 'warning')
        return redirect(url_for('bp_vehiculo.index'))

    try:
        vehiculo.estado = nuevo_estado
        db.session.commit()
        flash('Estado del vehículo actualizado.', 'success')
    except Exception:
        db.session.rollback()
        flash('No se pudo actualizar el estado.', 'danger')

    return redirect(url_for('bp_vehiculo.index'))
