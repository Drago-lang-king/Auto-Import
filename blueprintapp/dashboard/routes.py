from flask import Blueprint, render_template, abort
from flask_login import login_required, current_user
from sqlalchemy import func, extract
from datetime import date
from decimal import Decimal
from blueprintapp.app import db
from blueprintapp.vehiculos.models import Vehiculo
from blueprintapp.clientes.models import Cliente
from blueprintapp.empleados.models import Empleado
from blueprintapp.ventas.models import Venta
from blueprintapp.importaciones.models import Importacion
from blueprintapp.pagos.models import Pago

bp_dashboard = Blueprint('dashboard', __name__, url_prefix='/dashboard', template_folder='templates')

def obtener_cuentas(ventas):
    pendientes = []
    pagadas = []
    canceladas = []
    total_por_cobrar = Decimal('0.00')
    total_cobrado = Decimal('0.00')
    for venta in ventas:
        total = Decimal(str(venta.total))
        pagado = sum((Decimal(str(p.monto)) for p in venta.pagos), Decimal('0.00'))
        saldo = max(total - pagado, Decimal('0.00'))
        cuenta = {'venta': venta, 'total': total, 'pagado': pagado, 'saldo': saldo}
        estado = (venta.estado or '').strip().lower()
        if estado == 'cancelada':
            canceladas.append(cuenta)
        else:
            total_cobrado += min(pagado, total)
            if saldo > 0:
                pendientes.append(cuenta)
                total_por_cobrar += saldo
            else:
                pagadas.append(cuenta)
    return pendientes, pagadas, canceladas, total_por_cobrar, total_cobrado

@bp_dashboard.route('/admin')
@login_required
def admin():
    if not current_user.rol or current_user.rol.nombre.lower() != 'administrador':
        abort(403)

    total_vehiculos = db.session.query(func.count(Vehiculo.id_vehiculo)).scalar()
    total_clientes = db.session.query(func.count(Cliente.id_cliente)).scalar()
    total_empleados = db.session.query(func.count(Empleado.id_empleado)).scalar()
    total_ventas = db.session.query(func.count(Venta.id_venta)).scalar()
    total_importaciones = db.session.query(func.count(Importacion.id_importacion)).scalar()
    total_pagos = db.session.query(func.count(Pago.id_pago)).scalar()
    monto_ventas = db.session.query(func.coalesce(func.sum(Venta.total), 0)).scalar()

    anio_actual = date.today().year
    ventas_mensuales = db.session.query(
        extract('month', Venta.fecha_venta).label('mes'),
        func.sum(Venta.total).label('total')
    ).filter(
        extract('year', Venta.fecha_venta) == anio_actual
    ).group_by(
        extract('month', Venta.fecha_venta)
    ).all()

    meses = ['Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun', 'Jul', 'Ago', 'Sep', 'Oct', 'Nov', 'Dic']
    datos_ventas = [0] * 12
    for venta in ventas_mensuales:
        datos_ventas[int(venta.mes) - 1] = float(venta.total)

    vehiculos_estado = db.session.query(
        Vehiculo.estado,
        func.count(Vehiculo.id_vehiculo)
    ).group_by(Vehiculo.estado).all()

    vehiculos_estado = [
        {'estado': fila[0], 'cantidad': fila[1]}
        for fila in vehiculos_estado
    ]

    ultimas_ventas = Venta.query.order_by(Venta.fecha_venta.desc()).limit(5).all()
    ultimas_importaciones = Importacion.query.order_by(Importacion.fecha_importacion.desc()).limit(5).all()

    todas_las_ventas = Venta.query.order_by(Venta.fecha_venta.desc()).all()
    cuentas_pendientes, cuentas_pagadas, cuentas_canceladas, total_por_cobrar, total_cobrado = obtener_cuentas(todas_las_ventas)

    return render_template(
        'dashboard/admin.html',
        total_vehiculos=total_vehiculos,
        total_clientes=total_clientes,
        total_empleados=total_empleados,
        total_ventas=total_ventas,
        total_importaciones=total_importaciones,
        total_pagos=total_pagos,
        monto_ventas=monto_ventas,
        meses=meses,
        datos_ventas=datos_ventas,
        vehiculos_estado=vehiculos_estado,
        ultimas_ventas=ultimas_ventas,
        ultimas_importaciones=ultimas_importaciones,
        cuentas_pendientes=cuentas_pendientes,
        cuentas_pagadas=cuentas_pagadas,
        cuentas_canceladas=cuentas_canceladas,
        total_por_cobrar=total_por_cobrar,
        total_cobrado=total_cobrado
    )

@bp_dashboard.route('/empleado')
@login_required
def empleado():
    if not current_user.rol or current_user.rol.nombre.lower() not in ['empleado', 'vendedor']:
        abort(403)

    empleado = current_user.empleado
    if not empleado:
        abort(403)

    mis_ventas = Venta.query.filter_by(
        id_empleado=empleado.id_empleado
    ).order_by(Venta.fecha_venta.desc()).all()

    cuentas_pendientes, cuentas_pagadas, cuentas_canceladas, total_por_cobrar, total_cobrado = obtener_cuentas(mis_ventas)

    return render_template(
        'dashboard/empleado.html',
        empleado=empleado, cuentas_pendientes=cuentas_pendientes, cuentas_pagadas=cuentas_pagadas,
        cuentas_canceladas=cuentas_canceladas, total_por_cobrar=total_por_cobrar, total_cobrado=total_cobrado) 
