from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required
from blueprintapp.usuarios.models import Usuario

bp_auth = Blueprint('auth', __name__, url_prefix='/auth', template_folder='templates')

@bp_auth.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        usuario = Usuario.query.filter_by(username=username).first()

        if not usuario or not usuario.verificar_password(password):
            flash('Usuario o contraseña incorrectos.', 'danger')
            return redirect(url_for('auth.login'))

        if not usuario.estado:
            flash('Tu cuenta está desactivada.', 'warning')
            return redirect(url_for('auth.login'))

        if not usuario.rol or not usuario.rol.estado:
            flash('El rol de tu cuenta está desactivado.', 'warning')
            return redirect(url_for('auth.login'))

        login_user(usuario)

        if usuario.rol.nombre.lower() == 'administrador':
            return redirect(url_for('dashboard.admin'))
        return redirect(url_for('bp_empleado.dashboard'))
    return render_template('auth/login.html')

@bp_auth.route('/logout', methods=['POST'])
@login_required
def logout():
    logout_user()
    flash('Sesión cerrada correctamente.', 'success')
    return redirect(url_for('auth.login'))
