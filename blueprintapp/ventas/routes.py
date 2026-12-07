from datetime import date
from decimal import Decimal, InvalidOperation
from flask import Blueprint, render_template, request, redirect, url_for, flash, abort
from flask_login import login_required, current_user
from sqlalchemy import or_
from blueprintapp.app import db
from blueprintapp.ventas.models import Venta
from blueprintapp.detalle_venta.models import DetalleVenta
from blueprintapp.pagos.models import Pago
from blueprintapp.clientes.models import Cliente
from blueprintapp.vehiculos.models import Vehiculo

bp_venta = Blueprint('bp_venta', __name__, url_prefix='/ventas', template_folder='templates')

def rol_usuario():
    return current_user.rol.nombre.lower() if current_user.is_authenticated and current_user.rol else ''

def acceso_ventas():
    if rol_usuario() not in ['administrador', 'empleado', 'vendedor']:
        abort(403)

def es_administrador():
    return rol_usuario() == 'administrador'

def obtener_venta(id):
    venta = db.session.get(Venta, id)
    if not venta:
        abort(404)
    if not es_administrador():
        if not current_user.empleado or venta.id_empleado != current_user.empleado.id_empleado:
            abort(403)
    return venta

def calcular_pagado(venta):
    return sum((Decimal(str(p.monto)) for p in venta.pagos), Decimal('0.00'))

def calcular_saldo(venta):
    return Decimal(str(venta.total)) - calcular_pagado(venta)

@bp_venta.route('/')
@login_required
def index():
    acceso_ventas()
    consulta = Venta.query
    if not es_administrador():
        if not current_user.empleado:
            abort(403)
        consulta = consulta.filter_by(id_empleado=current_user.empleado.id_empleado)
    busqueda = request.args.get('q', '').strip()
    if busqueda:
        consulta = consulta.join(Cliente).filter(or_(Cliente.nombre.ilike(f'%{busqueda}%'), Cliente.apellido.ilike(f'%{busqueda}%'), Cliente.ci.ilike(f'%{busqueda}%')))
    ventas = consulta.order_by(Venta.id_venta.desc()).all()
    return render_template('ventas/index.html', ventas=ventas, busqueda=busqueda)

@bp_venta.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    acceso_ventas()
    if not current_user.empleado:
        flash('Tu usuario no tiene un empleado asociado.', 'danger')
        return redirect(url_for('bp_venta.index'))
    if request.method == 'POST':
        try:
            id_cliente = int(request.form.get('id_cliente', ''))
            ids = [int(valor) for valor in request.form.getlist('vehiculos')]
            pago_inicial = Decimal(request.form.get('pago_inicial', '0') or '0')
        except (ValueError, InvalidOperation):
            flash('Verifica los datos ingresados.', 'danger')
            return redirect(url_for('bp_venta.create'))
        if not ids or len(ids) != len(set(ids)) or not pago_inicial.is_finite() or pago_inicial < 0:
            flash('Selecciona vehículos válidos e ingresa un pago inicial correcto.', 'danger')
            return redirect(url_for('bp_venta.create'))
        cliente = db.session.get(Cliente, id_cliente)
        if not cliente:
            flash('El cliente seleccionado no existe.', 'danger')
            return redirect(url_for('bp_venta.create'))
        try:
            vehiculos = Vehiculo.query.filter(Vehiculo.id_vehiculo.in_(ids)).with_for_update().all()
            if len(vehiculos) != len(ids) or any(v.estado != 'Disponible' for v in vehiculos):
                raise ValueError('Uno o más vehículos ya no están disponibles.')
            total = sum((Decimal(str(v.precio_venta)) for v in vehiculos), Decimal('0.00'))
            if total <= 0 or pago_inicial > total:
                raise ValueError('El pago inicial no puede superar el total.')
            venta = Venta(fecha_venta=date.today(), total=total, estado='Confirmada', id_cliente=cliente.id_cliente, id_empleado=current_user.empleado.id_empleado)
            db.session.add(venta)
            db.session.flush()
            for vehiculo in vehiculos:
                db.session.add(DetalleVenta(id_venta=venta.id_venta, id_vehiculo=vehiculo.id_vehiculo, precio_venta=vehiculo.precio_venta))
                vehiculo.estado = 'Vendido'
            if pago_inicial > 0:
                db.session.add(Pago(fecha_pago=date.today(), monto=pago_inicial, metodo_pago=request.form.get('metodo_pago', 'Efectivo'), referencia=request.form.get('referencia', '').strip() or None, id_venta=venta.id_venta))
            db.session.commit()
            flash('Venta registrada correctamente.', 'success')
            return redirect(url_for('bp_venta.view', id=venta.id_venta))
        except Exception as error:
            db.session.rollback()
            flash(str(error) if isinstance(error, ValueError) else 'No se pudo registrar la venta. Verifica los datos.', 'danger')
            return redirect(url_for('bp_venta.create'))
    clientes = Cliente.query.order_by(Cliente.nombre, Cliente.apellido).all()
    vehiculos = Vehiculo.query.filter_by(estado='Disponible').order_by(Vehiculo.marca, Vehiculo.modelo).all()
    return render_template('ventas/create.html', clientes=clientes, vehiculos=vehiculos)

@bp_venta.route('/view/<int:id>')
@login_required
def view(id):
    acceso_ventas()
    venta = obtener_venta(id)
    pagado = calcular_pagado(venta)
    saldo = calcular_saldo(venta)
    return render_template('ventas/view.html', venta=venta, pagado=pagado, saldo=saldo, pagos=venta.pagos)

@bp_venta.route('/update/<int:id>', methods=['GET', 'POST'])
@login_required
def update(id):
    acceso_ventas()
    venta = obtener_venta(id)
    if venta.estado == 'Cancelada':
        flash('No se puede editar una venta cancelada.', 'warning')
        return redirect(url_for('bp_venta.view', id=id))
    if request.method == 'POST':
        try:
            id_cliente = int(request.form.get('id_cliente', ''))
            ids = [int(valor) for valor in request.form.getlist('vehiculos')]
        except ValueError:
            flash('Selecciona un cliente y vehículos válidos.', 'danger')
            return redirect(url_for('bp_venta.update', id=id))
        cliente = db.session.get(Cliente, id_cliente)
        if not cliente or not ids or len(ids) != len(set(ids)):
            flash('Verifica el cliente y los vehículos seleccionados.', 'danger')
            return redirect(url_for('bp_venta.update', id=id))
        try:
            detalles_actuales = list(venta.detalles)
            ids_actuales = {d.id_vehiculo for d in detalles_actuales}
            vehiculos = Vehiculo.query.filter(Vehiculo.id_vehiculo.in_(ids)).with_for_update().all()
            if len(vehiculos) != len(ids):
                raise ValueError('No se encontraron todos los vehículos.')
            for v in vehiculos:
                if v.estado != 'Disponible' and v.id_vehiculo not in ids_actuales:
                    raise ValueError('Uno de los vehículos seleccionados no está disponible.')
            total = sum((Decimal(str(v.precio_venta)) for v in vehiculos), Decimal('0.00'))
            if total <= 0 or total < calcular_pagado(venta):
                raise ValueError('El total no puede ser menor que los pagos ya registrados.')
            for detalle in detalles_actuales:
                detalle.vehiculo.estado = 'Disponible'
                db.session.delete(detalle)
            db.session.flush()
            for vehiculo in vehiculos:
                db.session.add(DetalleVenta(id_venta=venta.id_venta, id_vehiculo=vehiculo.id_vehiculo, precio_venta=vehiculo.precio_venta))
                vehiculo.estado = 'Vendido'
            venta.id_cliente = cliente.id_cliente
            venta.total = total
            db.session.commit()
            flash('Venta actualizada correctamente.', 'success')
            return redirect(url_for('bp_venta.view', id=id))
        except Exception as error:
            db.session.rollback()
            flash(str(error) if isinstance(error, ValueError) else 'No se pudo actualizar la venta.', 'danger')
            return redirect(url_for('bp_venta.update', id=id))
    clientes = Cliente.query.order_by(Cliente.nombre, Cliente.apellido).all()
    seleccionados = [d.id_vehiculo for d in venta.detalles]
    vehiculos = Vehiculo.query.filter(or_(Vehiculo.estado == 'Disponible', Vehiculo.id_vehiculo.in_(seleccionados))).order_by(Vehiculo.marca, Vehiculo.modelo).all()
    return render_template('ventas/update.html', venta=venta, clientes=clientes, vehiculos=vehiculos, seleccionados=seleccionados)

@bp_venta.route('/cancelar/<int:id>', methods=['POST'])
@login_required
def cancelar(id):
    acceso_ventas()
    venta = obtener_venta(id)
    if venta.estado == 'Cancelada':
        flash('Esta venta ya está cancelada.', 'warning')
        return redirect(url_for('bp_venta.index'))
    try:
        for detalle in venta.detalles:
            detalle.vehiculo.estado = 'Disponible'
        venta.estado = 'Cancelada'
        db.session.commit()
        flash('Venta cancelada correctamente.', 'success')
    except Exception:
        db.session.rollback()
        flash('No se pudo cancelar la venta.', 'danger')
    return redirect(url_for('bp_venta.index'))

@bp_venta.route('/delete/<int:id>', methods=['GET', 'POST'])
@login_required
def delete(id):
    acceso_ventas()
    if not es_administrador():
        abort(403)
    venta = db.session.get(Venta, id)
    if not venta:
        abort(404)
    if request.method == 'POST':
        try:
            for pago in list(venta.pagos):
                db.session.delete(pago)
            for detalle in list(venta.detalles):
                detalle.vehiculo.estado = 'Disponible'
                db.session.delete(detalle)
            db.session.flush()
            db.session.delete(venta)
            db.session.commit()
            flash('Venta, pagos y detalles eliminados correctamente.', 'success')
        except Exception as error:
            db.session.rollback()
            print('ERROR AL ELIMINAR VENTA:', repr(error))
            flash('No se pudo eliminar la venta. Revisa la terminal.', 'danger')
        return redirect(url_for('bp_venta.index'))
    return render_template('ventas/delete.html', venta=venta)



@bp_venta.route('/<int:id>/pago', methods=['POST'])
@login_required
def registrar_pago(id):
    acceso_ventas()
    venta = obtener_venta(id)
    if venta.estado == 'Cancelada':
        flash('No se pueden registrar pagos en una venta cancelada.', 'warning')
        return redirect(url_for('bp_venta.view', id=id))
    try:
        monto = Decimal(request.form.get('monto', '0'))
        metodo = request.form.get('metodo_pago', '').strip()
        referencia = request.form.get('referencia', '').strip() or None
        if not monto.is_finite() or monto <= 0 or monto > calcular_saldo(venta):
            raise ValueError('El monto debe ser positivo y no superar el saldo pendiente.')
        if not metodo:
            raise ValueError('Selecciona un método de pago.')
        pago = Pago(fecha_pago=date.today(), monto=monto, metodo_pago=metodo, referencia=referencia, id_venta=venta.id_venta)
        db.session.add(pago)
        db.session.commit()
        flash('Pago registrado correctamente.', 'success')
    except (ValueError, InvalidOperation) as error:
        db.session.rollback()
        flash(str(error), 'danger')
    except Exception:
        db.session.rollback()
        flash('No se pudo registrar el pago.', 'danger')
    return redirect(url_for('bp_venta.view', id=id))

@bp_venta.route('/factura/<int:id>')
@login_required
def factura(id):
    acceso_ventas()
    venta = obtener_venta(id)
    pagado = calcular_pagado(venta)
    saldo = calcular_saldo(venta)
    return render_template('ventas/factura.html', venta=venta, pagado=pagado, saldo=saldo, pagos=venta.pagos, fecha_emision=date.today())
