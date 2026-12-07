from datetime import date
from decimal import Decimal, InvalidOperation
from flask import Blueprint, render_template, request, redirect, url_for, flash, abort
from flask_login import login_required, current_user
from sqlalchemy import or_
from blueprintapp.app import db
from blueprintapp.pagos.models import Pago
from blueprintapp.ventas.models import Venta
bp_pago = Blueprint('bp_pago', __name__, url_prefix='/pagos', template_folder='templates')

def rol_usuario():
    return current_user.rol.nombre.lower() if current_user.is_authenticated and current_user.rol else ''

def acceso_pagos():
    if rol_usuario() not in ['administrador', 'empleado', 'vendedor']:
        abort(403)

def es_administrador():
    return rol_usuario() == 'administrador'

def obtener_pago(id):
    pago = db.session.get(Pago, id)
    if not pago:
        abort(404)
    if not es_administrador():
        if not current_user.empleado or pago.venta.id_empleado != current_user.empleado.id_empleado:
            abort(403)
    return pago

def calcular_pagado(venta):
    return sum((Decimal(str(p.monto)) for p in venta.pagos), Decimal('0.00'))

def actualizar_estado_venta(venta):
    if venta.estado != 'Cancelada':
        venta.estado = 'Pagada' if calcular_pagado(venta) >= Decimal(str(venta.total)) else 'Pendiente'

@bp_pago.route('/')
@login_required
def index():
    acceso_pagos()
    consulta = Pago.query.join(Venta)
    if not es_administrador():
        if not current_user.empleado:
            abort(403)
        consulta = consulta.filter(Venta.id_empleado == current_user.empleado.id_empleado)
    busqueda = request.args.get('q', '').strip()
    if busqueda:
        consulta = consulta.join(Venta.cliente).filter(or_(Venta.cliente.has(nombre=busqueda), Pago.metodo_pago.ilike(f'%{busqueda}%'), Pago.referencia.ilike(f'%{busqueda}%')))
    pagos = consulta.order_by(Pago.id_pago.desc()).all()
    return render_template('pagos/index.html', pagos=pagos, busqueda=busqueda)

@bp_pago.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    acceso_pagos()
    if request.method == 'POST':
        try:
            id_venta = int(request.form.get('id_venta', ''))
            monto = Decimal(request.form.get('monto', '0'))
            metodo = request.form.get('metodo_pago', '').strip()
            referencia = request.form.get('referencia', '').strip() or None
            fecha_texto = request.form.get('fecha_pago', '').strip()
            fecha_pago = date.fromisoformat(fecha_texto) if fecha_texto else date.today()
        except (ValueError, InvalidOperation):
            flash('Verifica los datos ingresados.', 'danger')
            return redirect(url_for('bp_pago.create'))
        venta = db.session.get(Venta, id_venta)
        if not venta:
            flash('La venta seleccionada no existe.', 'danger')
            return redirect(url_for('bp_pago.create'))
        if not es_administrador() and (not current_user.empleado or venta.id_empleado != current_user.empleado.id_empleado):
            abort(403)
        if venta.estado == 'Cancelada':
            flash('No se pueden registrar pagos en una venta cancelada.', 'warning')
            return redirect(url_for('bp_pago.create'))
        saldo = Decimal(str(venta.total)) - calcular_pagado(venta)
        if not monto.is_finite() or monto <= 0 or monto > saldo:
            flash('El monto debe ser positivo y no superar el saldo pendiente.', 'danger')
            return redirect(url_for('bp_pago.create'))
        if not metodo:
            flash('Selecciona un método de pago.', 'danger')
            return redirect(url_for('bp_pago.create'))
        try:
            pago = Pago(fecha_pago=fecha_pago, monto=monto, metodo_pago=metodo, referencia=referencia, id_venta=venta.id_venta)
            db.session.add(pago)
            db.session.flush()
            actualizar_estado_venta(venta)
            db.session.commit()
            flash('Pago registrado correctamente.', 'success')
            return redirect(url_for('bp_pago.view', id=pago.id_pago))
        except Exception:
            db.session.rollback()
            flash('No se pudo registrar el pago.', 'danger')
            return redirect(url_for('bp_pago.create'))
    consulta = Venta.query.filter(Venta.estado != 'Cancelada')
    if not es_administrador():
        if not current_user.empleado:
            abort(403)
        consulta = consulta.filter_by(id_empleado=current_user.empleado.id_empleado)
    ventas = [v for v in consulta.order_by(Venta.id_venta.desc()).all() if Decimal(str(v.total)) > calcular_pagado(v)]
    return render_template('pagos/create.html', ventas=ventas, fecha_actual=date.today())

@bp_pago.route('/view/<int:id>')
@login_required
def view(id):
    acceso_pagos()
    pago = obtener_pago(id)
    pagado = calcular_pagado(pago.venta)
    saldo = Decimal(str(pago.venta.total)) - pagado
    return render_template('pagos/view.html', pago=pago, pagado=pagado, saldo=saldo)

@bp_pago.route('/update/<int:id>', methods=['GET', 'POST'])
@login_required
def update(id):
    acceso_pagos()
    if not es_administrador():
        abort(403)
    pago = obtener_pago(id)
    if pago.venta.estado == 'Cancelada':
        flash('No se pueden modificar pagos de una venta cancelada.', 'warning')
        return redirect(url_for('bp_pago.view', id=id))
    if request.method == 'POST':
        try:
            monto = Decimal(request.form.get('monto', '0'))
            metodo = request.form.get('metodo_pago', '').strip()
            referencia = request.form.get('referencia', '').strip() or None
            fecha_texto = request.form.get('fecha_pago', '').strip()
            fecha_pago = date.fromisoformat(fecha_texto) if fecha_texto else pago.fecha_pago
        except (ValueError, InvalidOperation):
            flash('Verifica los datos ingresados.', 'danger')
            return redirect(url_for('bp_pago.update', id=id))
        otros_pagos = calcular_pagado(pago.venta) - Decimal(str(pago.monto))
        saldo_disponible = Decimal(str(pago.venta.total)) - otros_pagos
        if not monto.is_finite() or monto <= 0 or monto > saldo_disponible or not metodo:
            flash('Verifica el monto y el método de pago.', 'danger')
            return redirect(url_for('bp_pago.update', id=id))
        try:
            pago.monto = monto
            pago.metodo_pago = metodo
            pago.referencia = referencia
            pago.fecha_pago = fecha_pago
            actualizar_estado_venta(pago.venta)
            db.session.commit()
            flash('Pago actualizado correctamente.', 'success')
            return redirect(url_for('bp_pago.view', id=id))
        except Exception:
            db.session.rollback()
            flash('No se pudo actualizar el pago.', 'danger')
            return redirect(url_for('bp_pago.update', id=id))
    return render_template('pagos/update.html', pago=pago)

@bp_pago.route('/delete/<int:id>', methods=['GET', 'POST'])
@login_required
def delete(id):
    acceso_pagos()
    if not es_administrador():
        abort(403)
    pago = obtener_pago(id)
    if request.method == 'POST':
        try:
            venta = pago.venta
            db.session.delete(pago)
            db.session.flush()
            actualizar_estado_venta(venta)
            db.session.commit()
            flash('Pago eliminado correctamente.', 'success')
        except Exception:
            db.session.rollback()
            flash('No se pudo eliminar el pago.', 'danger')
        return redirect(url_for('bp_pago.index'))
    return render_template('pagos/delete.html', pago=pago)
