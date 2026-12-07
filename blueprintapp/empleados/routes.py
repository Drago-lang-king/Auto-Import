import os
import uuid
from datetime import datetime
from flask import request, render_template, redirect, url_for, Blueprint, current_app, abort
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename

from blueprintapp.app import db
from blueprintapp.empleados.models import Empleado

bp_empleado = Blueprint('bp_empleado', __name__, template_folder='templates')

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'webp'}


def guardar_foto(archivo):
    if archivo and archivo.filename:
        extension = archivo.filename.rsplit('.', 1)[-1].lower()

        if extension not in ALLOWED_EXTENSIONS:
            return None

        nombre = secure_filename(archivo.filename)
        nombre_archivo = f"{uuid.uuid4().hex}_{nombre}"

        carpeta = os.path.join(
            current_app.static_folder, 'uploads', 'empleados'
        )
        os.makedirs(carpeta, exist_ok=True)

        archivo.save(os.path.join(carpeta, nombre_archivo))

        return f"uploads/empleados/{nombre_archivo}"

    return None


@bp_empleado.route("/empleado")
def index():
    busqueda = request.args.get('buscar', '').strip()
    area = request.args.get('area', '').strip()
    estado = request.args.get('estado', '').strip()

    consulta = Empleado.query

    if busqueda:
        consulta = consulta.filter(
            db.or_(
                Empleado.nombre.ilike(f'%{busqueda}%'),
                Empleado.apellido_paterno.ilike(f'%{busqueda}%'),
                Empleado.apellido_materno.ilike(f'%{busqueda}%'),
                Empleado.ci.ilike(f'%{busqueda}%'),
                Empleado.cargo.ilike(f'%{busqueda}%')
            )
        )

    if area:
        consulta = consulta.filter_by(area_trabajo=area)

    if estado:
        consulta = consulta.filter_by(estado=estado)

    empleados = consulta.order_by(Empleado.id_empleado.desc()).all()

    total = Empleado.query.count()
    activos = Empleado.query.filter_by(estado='Activo').count()
    inactivos = Empleado.query.filter_by(estado='Inactivo').count()

    areas = db.session.query(
        Empleado.area_trabajo
    ).distinct().all()

    return render_template(
        'empleado/index.html',
        empleados=empleados,
        total=total,
        activos=activos,
        inactivos=inactivos,
        areas=[a[0] for a in areas],
        buscar=busqueda,
        area=area,
        estado=estado
    )


@bp_empleado.route("/create", methods=['GET', 'POST'])
def create():
    if request.method == 'GET':
        return render_template('empleado/create.html')

    foto = guardar_foto(request.files.get('foto'))

    if request.files.get('foto') and request.files['foto'].filename and not foto:
        return "Formato de fotografía no permitido. Use JPG, JPEG, PNG o WEBP.", 400

    fecha_nacimiento = request.form.get('fecha_nacimiento') or None
    fecha_contratacion = request.form.get('fecha_contratacion') or None

    empleado = Empleado(
        nombre=request.form['nombre'],
        apellido_paterno=request.form['apellido_paterno'],
        apellido_materno=request.form['apellido_materno'],
        ci=request.form['ci'],
        telefono=request.form.get('telefono'),
        direccion=request.form.get('direccion'),
        cargo=request.form['cargo'],
        email=request.form['email'],
        foto=foto,
        fecha_nacimiento=datetime.strptime(fecha_nacimiento, '%Y-%m-%d').date() if fecha_nacimiento else None,
        fecha_contratacion=datetime.strptime(fecha_contratacion, '%Y-%m-%d').date() if fecha_contratacion else None,
        area_trabajo=request.form['area_trabajo'],
        estado=request.form.get('estado', 'Activo'),
        observaciones=request.form.get('observaciones')
    )

    db.session.add(empleado)
    db.session.commit()

    return redirect(url_for('bp_empleado.index'))


@bp_empleado.route("/view/<int:id>")
def view(id):
    empleado = Empleado.query.get_or_404(id)
    return render_template('empleado/view.html', empleado=empleado)


@bp_empleado.route("/update/<int:id>", methods=['GET', 'POST'])
def update(id):
    empleado = Empleado.query.get_or_404(id)

    if request.method == 'GET':
        return render_template('empleado/update.html', empleado=empleado)

    empleado.nombre = request.form['nombre']
    empleado.apellido_paterno = request.form['apellido_paterno']
    empleado.apellido_materno = request.form['apellido_materno']
    empleado.ci = request.form['ci']
    empleado.telefono = request.form.get('telefono')
    empleado.direccion = request.form.get('direccion')
    empleado.cargo = request.form['cargo']
    empleado.email = request.form['email']
    empleado.area_trabajo = request.form['area_trabajo']
    empleado.estado = request.form.get('estado', 'Activo')
    empleado.observaciones = request.form.get('observaciones')

    fecha_nacimiento = request.form.get('fecha_nacimiento') or None
    fecha_contratacion = request.form.get('fecha_contratacion') or None

    empleado.fecha_nacimiento = datetime.strptime(fecha_nacimiento, '%Y-%m-%d').date() if fecha_nacimiento else None
    empleado.fecha_contratacion = datetime.strptime(fecha_contratacion, '%Y-%m-%d').date() if fecha_contratacion else None

    archivo = request.files.get('foto')

    if archivo and archivo.filename:
        nueva_foto = guardar_foto(archivo)

        if not nueva_foto:
            return "Formato de fotografía no permitido. Use JPG, JPEG, PNG o WEBP.", 400

        if empleado.foto:
            ruta_anterior = os.path.join(current_app.static_folder, empleado.foto)
            if os.path.isfile(ruta_anterior):
                os.remove(ruta_anterior)

        empleado.foto = nueva_foto

    db.session.commit()

    return redirect(url_for('bp_empleado.index'))


@bp_empleado.route("/delete/<int:id>", methods=['POST'])
def delete(id):
    empleado = Empleado.query.get_or_404(id)

    if empleado.foto:
        ruta_foto = os.path.join(current_app.static_folder, empleado.foto)
        if os.path.isfile(ruta_foto):
            os.remove(ruta_foto)

    db.session.delete(empleado)
    db.session.commit()

    return redirect(url_for('bp_empleado.index'))

@bp_empleado.route('/mi-panel')
@login_required
def dashboard():
    if not current_user.rol or current_user.rol.nombre.lower() == 'administrador':
        abort(403)

    empleado = current_user.empleado

    if not empleado:
        abort(403)

    return redirect(url_for('dashboard.empleado'))