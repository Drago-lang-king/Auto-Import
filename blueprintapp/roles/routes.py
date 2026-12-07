from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from blueprintapp.app import db
from blueprintapp.roles.models import Rol

bp_rol = Blueprint('bp_rol', __name__, url_prefix='/roles')


@bp_rol.route('/')
@login_required
def index():
    roles = Rol.query.order_by(Rol.id_rol.desc()).all()
    return render_template('roles/index.html', roles=roles)


@bp_rol.route('/crear', methods=['POST'])
@login_required
def crear():
    nombre = request.form['nombre'].strip()
    descripcion = request.form.get('descripcion', '').strip()

    if Rol.query.filter_by(nombre=nombre).first():
        flash('Ese rol ya existe.', 'warning')
        return redirect(url_for('bp_rol.index'))

    rol = Rol(nombre=nombre, descripcion=descripcion, estado=True)
    db.session.add(rol)
    db.session.commit()

    flash('Rol creado correctamente.', 'success')
    return redirect(url_for('bp_rol.index'))


@bp_rol.route('/estado/<int:id>', methods=['POST'])
@login_required
def cambiar_estado(id):
    rol = Rol.query.get_or_404(id)
    rol.estado = not rol.estado
    db.session.commit()

    flash('Estado del rol actualizado.', 'success')
    return redirect(url_for('bp_rol.index'))
from flask import Blueprint, render_template, request, redirect, url_for, flash, abort
from flask_login import login_required, current_user
from sqlalchemy import func
from blueprintapp.app import db
from blueprintapp.roles.models import Rol

bp_rol = Blueprint(
    'bp_rol',
    __name__,
    url_prefix='/roles',
    template_folder='templates'
)

def administrador_requerido():
    if not current_user.rol or current_user.rol.nombre.lower() != 'administrador':
        abort(403)


# LISTAR ROLES
@bp_rol.route('/')
@login_required
def index():
    administrador_requerido()

    roles = Rol.query.order_by(Rol.id_rol.desc()).all()

    total_roles = Rol.query.count()
    roles_activos = Rol.query.filter_by(estado=True).count()
    roles_inactivos = Rol.query.filter_by(estado=False).count()

    return render_template(
        'roles/index.html',
        roles=roles,
        total_roles=total_roles,
        roles_activos=roles_activos,
        roles_inactivos=roles_inactivos
    )


# CREAR ROL
@bp_rol.route('/crear', methods=['POST'])
@login_required
def crear():
    administrador_requerido()

    nombre = request.form.get('nombre', '').strip()
    descripcion = request.form.get('descripcion', '').strip()

    if not nombre:
        flash('El nombre del rol es obligatorio.', 'warning')
        return redirect(url_for('bp_rol.index'))

    if len(nombre) > 30 or len(descripcion) > 100:
        flash('El nombre o la descripción superan el límite permitido.', 'warning')
        return redirect(url_for('bp_rol.index'))

    existe = Rol.query.filter(
        func.lower(Rol.nombre) == nombre.lower()
    ).first()

    if existe:
        flash('Ya existe un rol con ese nombre.', 'warning')
        return redirect(url_for('bp_rol.index'))

    nuevo_rol = Rol(
        nombre=nombre,
        descripcion=descripcion,
        estado=True
    )

    db.session.add(nuevo_rol)
    db.session.commit()

    flash('Rol creado correctamente.', 'success')

    return redirect(url_for('bp_rol.index'))


# ACTIVAR O DESACTIVAR ROL
@bp_rol.route('/estado/<int:id>', methods=['POST'])
@login_required
def cambiar_estado(id):
    administrador_requerido()

    rol = Rol.query.get_or_404(id)

    if rol.nombre.lower() == 'administrador':
        flash('No se puede desactivar el rol Administrador.', 'warning')
        return redirect(url_for('bp_rol.index'))

    rol.estado = not rol.estado

    db.session.commit()

    flash('Estado del rol actualizado correctamente.', 'success')

    return redirect(url_for('bp_rol.index'))
