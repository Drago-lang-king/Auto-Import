
from flask import Blueprint, render_template, request, redirect, url_for, flash, abort
from flask_login import login_required, current_user
from blueprintapp.app import db
from blueprintapp.proveedores.models import Proveedor

bp_proveedor = Blueprint(
    'bp_proveedor',
    __name__,
    url_prefix='/proveedores',
    template_folder='templates'
)


# Verificar que el usuario sea administrador
def administrador_requerido():
    if not current_user.rol or current_user.rol.nombre.lower() != 'administrador':
        abort(403)

@bp_proveedor.route('/')
@login_required
def index():
    administrador_requerido()

    proveedores = Proveedor.query.order_by(
        Proveedor.id_proveedor.desc()
    ).all()

    return render_template(
        'proveedores/index.html',
        proveedores=proveedores,
        total_proveedores=Proveedor.query.count(),
        proveedores_activos=Proveedor.query.filter_by(estado=True).count(),
        proveedores_inactivos=Proveedor.query.filter_by(estado=False).count()
    )

@bp_proveedor.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    administrador_requerido()

    if request.method == 'POST':

        nombre_empresa = request.form.get('nombre_empresa', '').strip()
        pais = request.form.get('pais', '').strip()
        telefono = request.form.get('telefono', '').strip()
        correo = request.form.get('correo', '').strip()
        direccion = request.form.get('direccion', '').strip()

        if not nombre_empresa or not pais:
            flash('El nombre de la empresa y el país son obligatorios.', 'warning')
            return redirect(url_for('bp_proveedor.create'))

        proveedor = Proveedor(
            nombre_empresa=nombre_empresa,
            pais=pais,
            telefono=telefono or None,
            correo=correo or None,
            direccion=direccion or None,
            estado=True
        )

        try:
            db.session.add(proveedor)
            db.session.commit()

            flash('Proveedor registrado correctamente.', 'success')
            return redirect(url_for('bp_proveedor.index'))

        except Exception:
            db.session.rollback()
            flash('No se pudo registrar el proveedor.', 'danger')

    return render_template('proveedores/create.html')

@bp_proveedor.route('/detail/<int:id>')
@login_required
def detail(id):
    administrador_requerido()

    proveedor = Proveedor.query.get_or_404(id)

    return render_template(
        'proveedores/detail.html',
        proveedor=proveedor
    )


@bp_proveedor.route('/update/<int:id>', methods=['GET', 'POST'])
@login_required
def update(id):
    administrador_requerido()

    proveedor = Proveedor.query.get_or_404(id)

    if request.method == 'POST':

        nombre_empresa = request.form.get('nombre_empresa', '').strip()
        pais = request.form.get('pais', '').strip()
        telefono = request.form.get('telefono', '').strip()
        correo = request.form.get('correo', '').strip()
        direccion = request.form.get('direccion', '').strip()

        if not nombre_empresa or not pais:
            flash('El nombre de la empresa y el país son obligatorios.', 'warning')
            return redirect(url_for('bp_proveedor.update', id=id))

        proveedor.nombre_empresa = nombre_empresa
        proveedor.pais = pais
        proveedor.telefono = telefono or None
        proveedor.correo = correo or None
        proveedor.direccion = direccion or None

        try:
            db.session.commit()

            flash('Proveedor actualizado correctamente.', 'success')
            return redirect(url_for('bp_proveedor.index'))

        except Exception:
            db.session.rollback()
            flash('No se pudo actualizar el proveedor.', 'danger')

    return render_template(
        'proveedores/update.html',
        proveedor=proveedor
    )

@bp_proveedor.route('/estado/<int:id>', methods=['POST'])
@login_required
def cambiar_estado(id):
    administrador_requerido()

    proveedor = Proveedor.query.get_or_404(id)

    proveedor.estado = not proveedor.estado

    try:
        db.session.commit()

        if proveedor.estado:
            flash('Proveedor activado correctamente.', 'success')
        else:
            flash('Proveedor desactivado correctamente.', 'success')

    except Exception:
        db.session.rollback()
        flash('No se pudo cambiar el estado del proveedor.', 'danger')

    return redirect(url_for('bp_proveedor.index'))
