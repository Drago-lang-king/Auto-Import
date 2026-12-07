from flask import Blueprint, render_template, request, abort, send_file
from flask_login import login_required, current_user
from blueprintapp.ventas.models import Venta
from blueprintapp.detalle_venta.models import DetalleVenta
from datetime import date, datetime
from decimal import Decimal
from io import BytesIO
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from blueprintapp.app import db
from blueprintapp.ventas.models import Venta
from blueprintapp.pagos.models import Pago
from blueprintapp.empleados.models import Empleado
from blueprintapp.clientes.models import Cliente
from blueprintapp.vehiculos.models import Vehiculo
from blueprintapp.importaciones.models import Importacion
from blueprintapp.proveedores.models import Proveedor

bp_reportes = Blueprint('bp_reportes', __name__, url_prefix='/reportes', template_folder='templates')

def verificar_administrador():
    if not current_user.rol or current_user.rol.nombre.lower() != 'administrador':
        abort(403)

def obtener_fechas():
    inicio = request.args.get('fecha_inicio', '').strip()
    fin = request.args.get('fecha_fin', '').strip()
    try:
        inicio = date.fromisoformat(inicio) if inicio else None
        fin = date.fromisoformat(fin) if fin else None
    except ValueError:
        abort(400, description='Las fechas ingresadas no son válidas.')
    if inicio and fin and inicio > fin:
        abort(400, description='La fecha inicial no puede ser posterior a la fecha final.')
    return inicio, fin

def aplicar_fechas(consulta, campo, inicio, fin):
    if inicio:
        consulta = consulta.filter(campo >= inicio)
    if fin:
        consulta = consulta.filter(campo <= fin)
    return consulta

def obtener_pagado(venta):
    return sum((Decimal(str(p.monto)) for p in venta.pagos), Decimal('0.00'))

def generar_pdf(titulo, encabezados, filas, nombre):
    archivo = BytesIO()
    documento = SimpleDocTemplate(archivo, pagesize=landscape(A4), rightMargin=1.3*cm, leftMargin=1.3*cm, topMargin=1.5*cm, bottomMargin=1.5*cm)
    estilos = getSampleStyleSheet()
    estilo_titulo = ParagraphStyle('TituloReporte', parent=estilos['Title'], textColor=colors.HexColor('#123b53'), alignment=TA_CENTER, fontSize=17, spaceAfter=8)
    contenido = [Paragraph('AUTO IMPORT', estilos['Heading2']), Paragraph(titulo, estilo_titulo), Paragraph('Fecha de generación: ' + datetime.now().strftime('%d/%m/%Y %H:%M'), estilos['Normal']), Spacer(1, 18)]
    datos = [encabezados] + filas
    tabla = Table(datos, repeatRows=1, hAlign='CENTER')
    tabla.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#123b53')),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 8),
        ('GRID', (0,0), (-1,-1), 0.4, colors.HexColor('#d5e0e8')),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#f0f5f8')]),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
        ('TOPPADDING', (0,0), (-1,-1), 7),
        ('BOTTOMPADDING', (0,0), (-1,-1), 7)
    ]))
    contenido.append(tabla)
    documento.build(contenido)
    archivo.seek(0)
    return send_file(archivo, as_attachment=True, download_name=nombre, mimetype='application/pdf')

@bp_reportes.route('/')
@login_required
def index():
    verificar_administrador()
    return render_template('reportes/index.html')

@bp_reportes.route('/generar/<tipo>')
@login_required
def generar(tipo):
    verificar_administrador()
    inicio, fin = obtener_fechas()
    filas = []
    hoy = date.today()

    if tipo == 'ventas':
        consulta = aplicar_fechas(Venta.query, Venta.fecha_venta, inicio, fin)
        id_empleado = request.args.get('id_empleado', '').strip()
        id_cliente = request.args.get('id_cliente', '').strip()
        estado = request.args.get('estado', '').strip()
        if id_empleado:
            if not id_empleado.isdigit():
                abort(400)
            consulta = consulta.filter(Venta.id_empleado == int(id_empleado))
        if id_cliente:
            if not id_cliente.isdigit():
                abort(400)
            consulta = consulta.filter(Venta.id_cliente == int(id_cliente))
        if estado:
            consulta = consulta.filter(Venta.estado == estado)
        registros = consulta.order_by(Venta.fecha_venta.desc()).all()
        for v in registros:
            vehiculos = ', '.join(f'{d.vehiculo.marca} {d.vehiculo.modelo} ({d.vehiculo.anio})' for d in v.detalles)
            filas.append([v.id_venta, v.fecha_venta.strftime('%d/%m/%Y'), f'{v.cliente.nombre} {v.cliente.apellido}', f'{v.empleado.nombre} {v.empleado.apellido_paterno}', vehiculos or '-', f'Bs. {v.total}', v.estado])
        return generar_pdf('Reporte de ventas', ['N° Venta', 'Fecha', 'Cliente', 'Vendedor', 'Vehículo', 'Total', 'Estado'], filas, 'reporte_ventas.pdf')

    elif tipo == 'pagos':
        consulta = aplicar_fechas(Pago.query, Pago.fecha_pago, inicio, fin)
        id_cliente = request.args.get('id_cliente', '').strip()
        metodo_pago = request.args.get('metodo_pago', '').strip()
        if id_cliente:
            if not id_cliente.isdigit():
                abort(400)
            consulta = consulta.join(Pago.venta).filter(Venta.id_cliente == int(id_cliente))
        if metodo_pago:
            consulta = consulta.filter(Pago.metodo_pago == metodo_pago)
        registros = consulta.order_by(Pago.fecha_pago.desc()).all()
        for p in registros:
            vehiculos = ', '.join(f'{d.vehiculo.marca} {d.vehiculo.modelo} ({d.vehiculo.anio})' for d in p.venta.detalles)
            filas.append([p.id_pago, p.fecha_pago.strftime('%d/%m/%Y'), p.venta.id_venta, f'{p.venta.cliente.nombre} {p.venta.cliente.apellido}', f'{p.venta.empleado.nombre} {p.venta.empleado.apellido_paterno}', vehiculos or '-', p.metodo_pago, p.referencia or '-', f'Bs. {p.monto}'])
        return generar_pdf('Reporte de pagos recibidos', ['N° Pago', 'Fecha', 'Venta', 'Cliente', 'Vendedor', 'Vehículo', 'Método', 'Referencia', 'Monto'], filas, 'reporte_pagos.pdf')        
    
    elif tipo == 'deudas':
        consulta = aplicar_fechas(Venta.query, Venta.fecha_venta, inicio, fin)
        consulta = consulta.filter(db.func.lower(Venta.estado) != 'cancelada')
        id_cliente = request.args.get('id_cliente', '').strip()
        id_empleado = request.args.get('id_empleado', '').strip()
        if id_cliente:
            if not id_cliente.isdigit():
                abort(400)
            consulta = consulta.filter(Venta.id_cliente == int(id_cliente))
        if id_empleado:
            if not id_empleado.isdigit():
                abort(400)
            consulta = consulta.filter(Venta.id_empleado == int(id_empleado))
        registros = consulta.order_by(Venta.fecha_venta.desc()).all()
        for v in registros:
            pagado = obtener_pagado(v)
            saldo = max(Decimal(str(v.total)) - pagado, Decimal('0.00'))
            vehiculos = ', '.join(f'{d.vehiculo.marca} {d.vehiculo.modelo} ({d.vehiculo.anio})' for d in v.detalles)
            if saldo > 0:
                filas.append([v.id_venta, f'{v.cliente.nombre} {v.cliente.apellido}', f'{v.empleado.nombre} {v.empleado.apellido_paterno}', vehiculos or '-', f'Bs. {v.total}', f'Bs. {pagado}', f'Bs. {saldo}'])
        return generar_pdf('Reporte de cuentas pendientes', ['Venta', 'Cliente', 'Vendedor', 'Vehículo', 'Total', 'Pagado', 'Saldo'], filas, 'reporte_deudas.pdf')
    
    elif tipo == 'cancelaciones':
        consulta = aplicar_fechas(Venta.query, Venta.fecha_venta, inicio, fin)
        consulta = consulta.filter(db.func.lower(Venta.estado) == 'cancelada')
        id_cliente = request.args.get('id_cliente', '').strip()
        id_empleado = request.args.get('id_empleado', '').strip()
        if id_cliente:
            if not id_cliente.isdigit():
                abort(400)
            consulta = consulta.filter(Venta.id_cliente == int(id_cliente))
        if id_empleado:
            if not id_empleado.isdigit():
                abort(400)
            consulta = consulta.filter(Venta.id_empleado == int(id_empleado))
        registros = consulta.order_by(Venta.fecha_venta.desc()).all()
        for v in registros:
            filas.append([v.id_venta, v.fecha_venta.strftime('%d/%m/%Y'), f'{v.cliente.nombre} {v.cliente.apellido}', f'{v.empleado.nombre} {v.empleado.apellido_paterno}', f'Bs. {v.total}'])
        return generar_pdf('Reporte de ventas canceladas', ['Venta', 'Fecha', 'Cliente', 'Vendedor', 'Total'], filas, 'reporte_cancelaciones.pdf')


    elif tipo == 'empleados':
            consulta = Empleado.query
            id_empleado = request.args.get('id_empleado', '').strip()
            if id_empleado:
                if not id_empleado.isdigit():
                    abort(400)
                consulta = consulta.filter(Empleado.id_empleado == int(id_empleado))
            empleados = consulta.order_by(Empleado.nombre.asc()).all()
            total_general = Decimal('0.00')
            cobrado_general = Decimal('0.00')
            ventas_general = 0
            vehiculos_general = 0
            for e in empleados:
                ventas = aplicar_fechas(Venta.query.filter_by(id_empleado=e.id_empleado), Venta.fecha_venta, inicio, fin).filter(db.func.lower(Venta.estado) != 'cancelada').all()
                for v in ventas:
                    detalles = DetalleVenta.query.filter_by(id_venta=v.id_venta).all()
                    pagado = obtener_pagado(v)
                    saldo = max(Decimal(str(v.total)) - pagado, Decimal('0.00'))
                    for d in detalles:
                        nombre = f'{d.vehiculo.marca} {d.vehiculo.modelo} ({d.vehiculo.anio})'
                        filas.append([e.id_empleado, f'{e.nombre} {e.apellido_paterno} {e.apellido_materno or ""}', 1, nombre, f'Bs. {d.precio_venta}', f'Bs. {pagado}', f'Bs. {saldo}'])
                        vehiculos_general += 1
                    total_general += Decimal(str(v.total))
                    cobrado_general += pagado
                    ventas_general += 1
            saldo_general = max(total_general - cobrado_general, Decimal('0.00'))
            filas.append(['', 'TOTAL GENERAL', ventas_general, f'{vehiculos_general} vehículos', f'Bs. {total_general}', f'Bs. {cobrado_general}', f'Bs. {saldo_general}'])
            return generar_pdf('Reporte de desempeño de empleados', ['Código', 'Empleado', 'Ventas', 'Vehículo vendido', 'Total vendido', 'Cobrado', 'Saldo pendiente'], filas, 'reporte_empleados.pdf')
    
    elif tipo == 'clientes':
        consulta = Cliente.query
        id_cliente = request.args.get('id_cliente', '').strip()
        if id_cliente:
            if not id_cliente.isdigit():
                abort(400)
            consulta = consulta.filter(Cliente.id_cliente == int(id_cliente))
        registros = consulta.order_by(Cliente.nombre.asc()).all()
        for c in registros:
            ventas = aplicar_fechas(Venta.query.filter_by(id_cliente=c.id_cliente), Venta.fecha_venta, inicio, fin).filter(db.func.lower(Venta.estado) != 'cancelada').all()
            total = sum((Decimal(str(v.total)) for v in ventas), Decimal('0.00'))
            pagado = sum((obtener_pagado(v) for v in ventas), Decimal('0.00'))
            saldo = max(total - pagado, Decimal('0.00'))
            for v in ventas:
                detalles = DetalleVenta.query.filter_by(id_venta=v.id_venta).all()
                for d in detalles:
                    nombre = f'{d.vehiculo.marca} {d.vehiculo.modelo} ({d.vehiculo.anio})'
                    filas.append([c.id_cliente, f'{c.nombre} {c.apellido}', c.ci, v.id_venta, nombre, f'Bs. {v.total}', f'Bs. {obtener_pagado(v)}', f'Bs. {max(Decimal(str(v.total)) - obtener_pagado(v), Decimal("0.00"))}'])
        return generar_pdf('Historial de clientes', ['Código', 'Cliente', 'CI', 'Venta', 'Vehículo', 'Total', 'Pagado', 'Saldo'], filas, 'reporte_clientes.pdf')

    elif tipo == 'inventario':
        consulta = Vehiculo.query
        marca = request.args.get('marca', '').strip()
        estado = request.args.get('estado', '').strip()
        anio_desde = request.args.get('anio_desde', '').strip()
        anio_hasta = request.args.get('anio_hasta', '').strip()
        if marca:
            consulta = consulta.filter(Vehiculo.marca == marca)
        if estado:
            consulta = consulta.filter(Vehiculo.estado == estado)
        if anio_desde:
            if not anio_desde.isdigit():
                abort(400)
            consulta = consulta.filter(Vehiculo.anio >= int(anio_desde))
        if anio_hasta:
            if not anio_hasta.isdigit():
                abort(400)
            consulta = consulta.filter(Vehiculo.anio <= int(anio_hasta))
        if anio_desde and anio_hasta and int(anio_desde) > int(anio_hasta):
            abort(400, description='El año inicial no puede ser mayor al año final.')
        registros = consulta.order_by(Vehiculo.marca.asc(), Vehiculo.modelo.asc()).all()
        for v in registros:
            filas.append([v.id_vehiculo, v.marca, v.modelo, v.anio, v.numero_chasis, f'Bs. {v.precio_compra}', f'Bs. {v.precio_venta}', v.estado])
        return generar_pdf('Reporte de inventario', ['Código', 'Marca', 'Modelo', 'Año', 'Chasis', 'Precio compra', 'Precio venta', 'Estado'], filas, 'reporte_inventario.pdf')
   
    elif tipo == 'importaciones':
        consulta = aplicar_fechas(Importacion.query, Importacion.fecha_importacion, inicio, fin)
        id_proveedor = request.args.get('id_proveedor', '').strip()
        estado = request.args.get('estado', '').strip()
        if id_proveedor:
            if not id_proveedor.isdigit():
                abort(400)
            consulta = consulta.filter(Importacion.id_proveedor == int(id_proveedor))
        if estado:
            consulta = consulta.filter(Importacion.estado == estado)
        registros = consulta.order_by(Importacion.fecha_importacion.desc()).all()
        for i in registros:
            vehiculos = Vehiculo.query.filter_by(id_importacion=i.id_importacion).all()
            nombres_vehiculos = ', '.join(f'{v.marca} {v.modelo} ({v.anio})' for v in vehiculos)
            filas.append([i.id_importacion, i.fecha_importacion.strftime('%d/%m/%Y'), i.proveedor.nombre_empresa, i.pais_origen, nombres_vehiculos or '-', len(vehiculos), f'Bs. {i.costo_total}', i.estado])
        return generar_pdf('Reporte de importaciones', ['Código', 'Fecha', 'Proveedor', 'País', 'Vehículos importados', 'Cantidad', 'Costo total', 'Estado'], filas, 'reporte_importaciones.pdf')

    abort(404)
    
@bp_reportes.route('/ventas')
@login_required
def ventas():
    verificar_administrador()
    empleados = Empleado.query.order_by(Empleado.nombre.asc()).all()
    clientes = Cliente.query.order_by(Cliente.nombre.asc()).all()
    return render_template('reportes/ventas.html', empleados=empleados, clientes=clientes)   

@bp_reportes.route('/pagos')
@login_required
def reporte_pagos():
    verificar_administrador()
    clientes = Cliente.query.order_by(Cliente.nombre.asc()).all()
    return render_template('reportes/pagos.html', clientes=clientes) 

@bp_reportes.route('/deudas')
@login_required
def reporte_deudas():
    verificar_administrador()
    clientes = Cliente.query.order_by(Cliente.nombre.asc()).all()
    empleados = Empleado.query.order_by(Empleado.nombre.asc()).all()
    return render_template('reportes/deudas.html', clientes=clientes, empleados=empleados)

@bp_reportes.route('/cancelaciones')
@login_required
def reporte_cancelaciones():
    verificar_administrador()
    clientes = Cliente.query.order_by(Cliente.nombre.asc()).all()
    empleados = Empleado.query.order_by(Empleado.nombre.asc()).all()
    return render_template('reportes/cancelaciones.html', clientes=clientes, empleados=empleados)

@bp_reportes.route('/empleados')
@login_required
def reporte_empleados():
    verificar_administrador()
    empleados = Empleado.query.order_by(Empleado.nombre.asc()).all()
    return render_template('reportes/empleados.html', empleados=empleados)

@bp_reportes.route('/clientes')
@login_required
def reporte_clientes():
    verificar_administrador()
    clientes = Cliente.query.order_by(Cliente.nombre.asc()).all()
    return render_template('reportes/clientes.html', clientes=clientes)

@bp_reportes.route('/inventario')
@login_required
def reporte_inventario():
    verificar_administrador()
    marcas = db.session.query(Vehiculo.marca).distinct().order_by(Vehiculo.marca.asc()).all()
    marcas = [m[0] for m in marcas if m[0]]
    return render_template('reportes/inventario.html', marcas=marcas)

@bp_reportes.route('/importaciones')
@login_required
def reporte_importaciones():
    verificar_administrador()
    proveedores = Proveedor.query.order_by(Proveedor.nombre_empresa.asc()).all()
    return render_template('reportes/importaciones.html', proveedores=proveedores)