from flask import Blueprint, render_template, request, redirect, url_for, flash, abort
from flask_login import login_required, current_user
from sqlalchemy import or_
from blueprintapp.app import db
from blueprintapp.clientes.models import Cliente

bp_cliente = Blueprint('bp_cliente', __name__, url_prefix='/clientes', template_folder='templates')
# ==================== PERMISOS ====================
def acceso_clientes():
    if not current_user.rol or current_user.rol.nombre.lower() not in ['administrador', 'empleado', 'vendedor']:
        abort(403)

def administrador_requerido():
    if not current_user.rol or current_user.rol.nombre.lower() != 'administrador':
        abort(403)

# ==================== LISTAR CLIENTES ====================
@bp_cliente.route('/')
@login_required
def index():
    acceso_clientes()
    busqueda = request.args.get('buscar', '').strip()
    consulta = Cliente.query

    if busqueda:
        patron = f'%{busqueda}%'
        consulta = consulta.filter(or_(
            Cliente.nombre.ilike(patron),
            Cliente.apellido.ilike(patron),
            Cliente.ci.ilike(patron),
            Cliente.telefono.ilike(patron)
        ))

    clientes = consulta.order_by(Cliente.id_cliente.desc()).all()
    total_clientes = Cliente.query.count()

    return render_template(
        'clientes/index.html',
        clientes=clientes,
        total_clientes=total_clientes,
        resultados=len(clientes),
        busqueda=busqueda
    )

# ==================== REGISTRAR CLIENTE ====================
@bp_cliente.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    acceso_clientes()

    if request.method == 'POST':
        nombre = request.form.get('nombre', '').strip()
        apellido = request.form.get('apellido', '').strip()
        ci = request.form.get('ci', '').strip()
        telefono = request.form.get('telefono', '').strip()
        correo = request.form.get('correo', '').strip()
        direccion = request.form.get('direccion', '').strip()

        if not nombre or not apellido or not ci:
            flash('Nombre, apellido y CI son obligatorios.', 'danger')
            return render_template('clientes/create.html')

        if Cliente.query.filter_by(ci=ci).first():
            flash('Ya existe un cliente registrado con esa CI.', 'warning')
            return render_template('clientes/create.html')

        try:
            nuevo_cliente = Cliente(
                nombre=nombre,
                apellido=apellido,
                ci=ci,
                telefono=telefono or None,
                correo=correo or None,
                direccion=direccion or None
            )
            db.session.add(nuevo_cliente)
            db.session.commit()
            flash('Cliente registrado correctamente.', 'success')
            return redirect(url_for('bp_cliente.index'))

        except Exception:
            db.session.rollback()
            flash('Error al registrar el cliente.', 'danger')

    return render_template('clientes/create.html')

# ==================== VER CLIENTE ====================
@bp_cliente.route('/view/<int:id>')
@login_required
def view(id):
    acceso_clientes()
    cliente = db.session.get(Cliente, id)

    if not cliente:
        abort(404)

    return render_template('clientes/view.html', cliente=cliente)

# ==================== EDITAR CLIENTE ====================
@bp_cliente.route('/update/<int:id>', methods=['GET', 'POST'])
@login_required
def update(id):
    administrador_requerido()
    cliente = db.session.get(Cliente, id)

    if not cliente:
        abort(404)

    if request.method == 'POST':
        nombre = request.form.get('nombre', '').strip()
        apellido = request.form.get('apellido', '').strip()
        ci = request.form.get('ci', '').strip()
        telefono = request.form.get('telefono', '').strip()
        correo = request.form.get('correo', '').strip()
        direccion = request.form.get('direccion', '').strip()

        if not nombre or not apellido or not ci:
            flash('Nombre, apellido y CI son obligatorios.', 'danger')
            return render_template('clientes/update.html', cliente=cliente)

        existente = Cliente.query.filter(
            Cliente.ci == ci,
            Cliente.id_cliente != id
        ).first()

        if existente:
            flash('La CI ingresada pertenece a otro cliente.', 'warning')
            return render_template('clientes/update.html', cliente=cliente)

        try:
            cliente.nombre = nombre
            cliente.apellido = apellido
            cliente.ci = ci
            cliente.telefono = telefono or None
            cliente.correo = correo or None
            cliente.direccion = direccion or None

            db.session.commit()
            flash('Cliente actualizado correctamente.', 'success')
            return redirect(url_for('bp_cliente.view', id=cliente.id_cliente))

        except Exception:
            db.session.rollback()
            flash('Error al actualizar el cliente.', 'danger')

    return render_template('clientes/update.html', cliente=cliente)

# ==================== ELIMINAR CLIENTE ====================
@bp_cliente.route('/delete/<int:id>', methods=['POST'])
@login_required
def delete(id):
    administrador_requerido()
    cliente = db.session.get(Cliente, id)

    if not cliente:
        abort(404)

    if cliente.ventas:
        flash('No se puede eliminar este cliente porque tiene ventas registradas.', 'warning')
        return redirect(url_for('bp_cliente.index'))

    try:
        db.session.delete(cliente)
        db.session.commit()
        flash('Cliente eliminado correctamente.', 'success')

    except Exception:
        db.session.rollback()
        flash('No se pudo eliminar el cliente.', 'danger')

    return redirect(url_for('bp_cliente.index'))
