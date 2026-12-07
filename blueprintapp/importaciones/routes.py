from flask import Blueprint, render_template, request, redirect, url_for, flash, abort
from flask_login import login_required, current_user
from blueprintapp.app import db
from blueprintapp.importaciones.models import Importacion
from blueprintapp.proveedores.models import Proveedor

bp_importacion = Blueprint(
    'bp_importacion',
    __name__,
    url_prefix='/importaciones',
    template_folder='templates'
)


# verificando que el usuario sea administrador
def administrador_requerido():
    if not current_user.rol or current_user.rol.nombre.lower() != 'administrador':
        abort(403)


# listar importaciones
@bp_importacion.route('/')
@login_required
def index():
    administrador_requerido()

    importaciones = Importacion.query.order_by(
        Importacion.id_importacion.desc()
    ).all()

    return render_template(
        'importaciones/index.html',
        importaciones=importaciones,
        total_importaciones=Importacion.query.count(),
        importaciones_pendientes=Importacion.query.filter_by(estado='Pendiente').count(),
        importaciones_transito=Importacion.query.filter_by(estado='En tránsito').count(),
        importaciones_recibidas=Importacion.query.filter_by(estado='Recibida').count(),
        importaciones_canceladas=Importacion.query.filter_by(estado='Cancelada').count()
    )

@bp_importacion.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    administrador_requerido()

    if request.method == 'POST':

        fecha_importacion = request.form.get('fecha_importacion', '').strip()
        pais_origen = request.form.get('pais_origen', '').strip()
        costo_total = request.form.get('costo_total', '').strip()
        estado = request.form.get('estado', '').strip()
        id_proveedor = request.form.get('id_proveedor', '').strip()

        if not all([fecha_importacion, pais_origen, costo_total, estado, id_proveedor]):
            flash('Todos los campos obligatorios deben completarse.', 'warning')
            return redirect(url_for('bp_importacion.create'))

        from datetime import date
        from decimal import Decimal, InvalidOperation

        try:
            fecha = date.fromisoformat(fecha_importacion)
            costo = Decimal(costo_total)

            if costo < 0:
                raise ValueError

            proveedor = Proveedor.query.get(int(id_proveedor))

            if not proveedor:
                flash('El proveedor seleccionado no existe.', 'warning')
                return redirect(url_for('bp_importacion.create'))

            importacion = Importacion(
                fecha_importacion=fecha,
                pais_origen=pais_origen,
                costo_total=costo,
                estado=estado,
                id_proveedor=proveedor.id_proveedor
            )

            db.session.add(importacion)
            db.session.commit()

            flash('Importación registrada correctamente.', 'success')
            return redirect(url_for('bp_importacion.index'))

        except (ValueError, InvalidOperation):
            flash('Verifica la fecha y el costo ingresado.', 'warning')
        except Exception:
            db.session.rollback()
            flash('No se pudo registrar la importación.', 'danger')

    proveedores = Proveedor.query.filter_by(estado=True).order_by(
        Proveedor.nombre_empresa
    ).all()

    return render_template(
        'importaciones/create.html',
        proveedores=proveedores
    )

@bp_importacion.route('/view/<int:id>')
@login_required
def view(id):
    administrador_requerido()

    importacion = Importacion.query.get_or_404(id)

    return render_template(
        'importaciones/view.html',
        importacion=importacion
    )


@bp_importacion.route('/update/<int:id>', methods=['GET', 'POST'])
@login_required
def update(id):
    administrador_requerido()

    importacion = Importacion.query.get_or_404(id)

    if request.method == 'POST':

        fecha_importacion = request.form.get('fecha_importacion', '').strip()
        pais_origen = request.form.get('pais_origen', '').strip()
        costo_total = request.form.get('costo_total', '').strip()
        estado = request.form.get('estado', '').strip()
        id_proveedor = request.form.get('id_proveedor', '').strip()

        if not all([fecha_importacion, pais_origen, costo_total, estado, id_proveedor]):
            flash('Todos los campos obligatorios deben completarse.', 'warning')
            return redirect(url_for('bp_importacion.update', id=id))

        from datetime import date
        from decimal import Decimal, InvalidOperation

        try:
            fecha = date.fromisoformat(fecha_importacion)
            costo = Decimal(costo_total)
            proveedor = Proveedor.query.get(int(id_proveedor))

            if costo < 0 or not proveedor:
                raise ValueError

            importacion.fecha_importacion = fecha
            importacion.pais_origen = pais_origen
            importacion.costo_total = costo
            importacion.estado = estado
            importacion.id_proveedor = proveedor.id_proveedor

            db.session.commit()

            flash('Importación actualizada correctamente.', 'success')
            return redirect(url_for('bp_importacion.index'))

        except (ValueError, InvalidOperation):
            flash('Verifica los datos ingresados.', 'warning')
        except Exception:
            db.session.rollback()
            flash('No se pudo actualizar la importación.', 'danger')

    proveedores = Proveedor.query.filter_by(estado=True).order_by(
        Proveedor.nombre_empresa
    ).all()

    return render_template(
        'importaciones/update.html',
        importacion=importacion,
        proveedores=proveedores
    )

@bp_importacion.route('/delete/<int:id>', methods=['POST'])
@login_required
def delete(id):
    administrador_requerido()

    importacion = Importacion.query.get_or_404(id)

    try:
        db.session.delete(importacion)
        db.session.commit()

        flash('Importación eliminada correctamente.', 'success')

    except Exception:
        db.session.rollback()
        flash('No se pudo eliminar la importación. Verifica si tiene registros relacionados.', 'danger')

    return redirect(url_for('bp_importacion.index'))
