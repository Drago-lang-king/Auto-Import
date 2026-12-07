from flask import Blueprint, render_template, request, redirect, url_for, flash, abort
from flask_login import login_required, current_user
from sqlalchemy import func
from blueprintapp.app import db
from blueprintapp.usuarios.models import Usuario
from blueprintapp.empleados.models import Empleado
from blueprintapp.roles.models import Rol

bp_usuario = Blueprint('bp_usuario', __name__, url_prefix='/usuarios', template_folder='templates')

def administrador_requerido():
    if not current_user.rol or current_user.rol.nombre.lower() != 'administrador':
        abort(403)

def obtener_datos():
    usuarios = Usuario.query.order_by(Usuario.id_usuario.desc()).all()
    empleados_disponibles = Empleado.query.filter(
        Empleado.estado == 'Activo',
        ~Empleado.id_empleado.in_(
            db.session.query(Usuario.id_empleado).filter(Usuario.id_empleado.isnot(None))
        )
    ).order_by(Empleado.nombre).all()
    roles = Rol.query.filter_by(estado=True).order_by(Rol.nombre).all()
    return usuarios, empleados_disponibles, roles

@bp_usuario.route('/')
@login_required
def index():
    administrador_requerido()
    usuarios, empleados_disponibles, roles = obtener_datos()
    return render_template(
        'usuarios/index.html',
        usuarios=usuarios,
        empleados_disponibles=empleados_disponibles,
        roles=roles,
        total_usuarios=Usuario.query.count(),
        usuarios_activos=Usuario.query.filter_by(estado=True).count(),
        usuarios_inactivos=Usuario.query.filter_by(estado=False).count()
    )

@bp_usuario.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    administrador_requerido()
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        id_empleado = request.form.get('id_empleado', type=int)
        id_rol = request.form.get('id_rol', type=int)

        if not username or not password or not id_empleado or not id_rol:
            flash('Completa todos los campos.', 'warning')
            return redirect(url_for('bp_usuario.create'))

        if len(username) > 50 or len(password) < 8:
            flash('El usuario admite hasta 50 caracteres y la contraseña debe tener al menos 8.', 'warning')
            return redirect(url_for('bp_usuario.create'))

        if Usuario.query.filter(func.lower(Usuario.username) == username.lower()).first():
            flash('El nombre de usuario ya existe.', 'warning')
            return redirect(url_for('bp_usuario.create'))

        empleado = db.session.get(Empleado, id_empleado)
        rol = db.session.get(Rol, id_rol)

        if not empleado or empleado.estado != 'Activo':
            flash('Selecciona un empleado activo.', 'warning')
            return redirect(url_for('bp_usuario.create'))

        if Usuario.query.filter_by(id_empleado=id_empleado).first():
            flash('Este empleado ya tiene una cuenta.', 'warning')
            return redirect(url_for('bp_usuario.create'))

        if not rol or not rol.estado:
            flash('Selecciona un rol activo.', 'warning')
            return redirect(url_for('bp_usuario.create'))

        usuario = Usuario(
            username=username,
            id_empleado=id_empleado,
            id_rol=id_rol,
            estado=True
        )
        usuario.establecer_password(password)

        try:
            db.session.add(usuario)
            db.session.commit()
            flash('Usuario creado correctamente.', 'success')
            return redirect(url_for('bp_usuario.index'))
        except Exception:
            db.session.rollback()
            flash('No se pudo crear el usuario.', 'danger')

    _, empleados_disponibles, roles = obtener_datos()
    return render_template(
        'usuarios/create.html',
        empleados=empleados_disponibles,
        roles=roles
    )

@bp_usuario.route('/update/<int:id>', methods=['GET', 'POST'])
@login_required
def update(id):
    administrador_requerido()
    usuario = Usuario.query.get_or_404(id)

    if usuario.rol and usuario.rol.nombre.lower() == 'administrador':
        flash('La cuenta Administrador está protegida.', 'warning')
        return redirect(url_for('bp_usuario.index'))

    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        id_rol = request.form.get('id_rol', type=int)

        if not username or not id_rol or len(username) > 50:
            flash('Verifica los campos obligatorios.', 'warning')
            return redirect(url_for('bp_usuario.update', id=id))

        existe = Usuario.query.filter(
            func.lower(Usuario.username) == username.lower(),
            Usuario.id_usuario != id
        ).first()

        rol = db.session.get(Rol, id_rol)

        if existe:
            flash('El nombre de usuario ya existe.', 'warning')
            return redirect(url_for('bp_usuario.update', id=id))

        if not rol or not rol.estado:
            flash('Selecciona un rol válido y activo.', 'warning')
            return redirect(url_for('bp_usuario.update', id=id))

        usuario.username = username
        usuario.id_rol = id_rol

        try:
            db.session.commit()
            flash('Usuario actualizado correctamente.', 'success')
            return redirect(url_for('bp_usuario.index'))
        except Exception:
            db.session.rollback()
            flash('No se pudo actualizar el usuario.', 'danger')

    roles = Rol.query.filter_by(estado=True).order_by(Rol.nombre).all()
    return render_template('usuarios/update.html', usuario=usuario, roles=roles)

@bp_usuario.route('/delete/<int:id>', methods=['GET', 'POST'])
@login_required
def delete(id):
    administrador_requerido()
    usuario = Usuario.query.get_or_404(id)

    if usuario.id_usuario == current_user.id_usuario:
        flash('No puedes desactivar tu propia cuenta.', 'warning')
        return redirect(url_for('bp_usuario.index'))

    if usuario.rol and usuario.rol.nombre.lower() == 'administrador':
        flash('La cuenta Administrador está protegida.', 'warning')
        return redirect(url_for('bp_usuario.index'))

    if request.method == 'POST':
        usuario.estado = False
        try:
            db.session.commit()
            flash('Cuenta desactivada correctamente.', 'success')
        except Exception:
            db.session.rollback()
            flash('No se pudo desactivar la cuenta.', 'danger')
        return redirect(url_for('bp_usuario.index'))

    return render_template('usuarios/delete.html', usuario=usuario)

@bp_usuario.route('/estado/<int:id>', methods=['POST'])
@login_required
def cambiar_estado(id):
    administrador_requerido()
    usuario = Usuario.query.get_or_404(id)

    if usuario.id_usuario == current_user.id_usuario:
        flash('No puedes cambiar el estado de tu propia cuenta.', 'warning')
        return redirect(url_for('bp_usuario.index'))

    if usuario.rol and usuario.rol.nombre.lower() == 'administrador':
        flash('La cuenta Administrador está protegida.', 'warning')
        return redirect(url_for('bp_usuario.index'))

    usuario.estado = not usuario.estado

    try:
        db.session.commit()
        flash('Estado actualizado correctamente.', 'success')
    except Exception:
        db.session.rollback()
        flash('No se pudo actualizar el estado.', 'danger')

    return redirect(url_for('bp_usuario.index'))

@bp_usuario.route('/password/<int:id>', methods=['POST'])
@login_required
def restablecer_password(id):
    administrador_requerido()
    usuario = Usuario.query.get_or_404(id)
    password = request.form.get('password', '')

    if len(password) < 8:
        flash('La contraseña debe tener al menos 8 caracteres.', 'warning')
        return redirect(url_for('bp_usuario.index'))

    if usuario.rol and usuario.rol.nombre.lower() == 'administrador':
        flash('La cuenta Administrador está protegida.', 'warning')
        return redirect(url_for('bp_usuario.index'))

    usuario.establecer_password(password)

    try:
        db.session.commit()
        flash('Contraseña actualizada correctamente.', 'success')
    except Exception:
        db.session.rollback()
        flash('No se pudo actualizar la contraseña.', 'danger')

    return redirect(url_for('bp_usuario.index'))
