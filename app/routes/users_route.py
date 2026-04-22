from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, login_required
from app.models.users import User
from app.models.perfil import Perfil
from app import db

bp = Blueprint('user', __name__, url_prefix='/usuarios')

@bp.route('/')
@login_required
def index():
    data = User.query.all()
    return render_template('users/index.html', data=data)

@bp.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        nombre = request.form['nombre']
        email = request.form['email']
        password = request.form['passwordUser']
        confirm = request.form.get('confirmPassword', '')

        if password != confirm:
            flash('Las contraseñas no coinciden.', 'danger')
            return render_template('users/add.html')
        if User.query.filter_by(nombre=nombre).first():
            flash('El nombre de usuario ya está en uso.', 'danger')
            return render_template('users/add.html')
        if User.query.filter_by(email=email).first():
            flash('El email ya está registrado.', 'danger')
            return render_template('users/add.html')

        new_user = User(nombre=nombre, email=email)
        new_user.set_password(password)
        db.session.add(new_user)
        db.session.flush()
        perfil = Perfil(usuario_id=new_user.id, bio='')
        db.session.add(perfil)
        db.session.commit()

        login_user(new_user)
        flash(f'¡Cuenta creada! Bienvenido, {nombre}.', 'success')
        return redirect(url_for('publicacion.index'))

    return render_template('users/add.html')

@bp.route('/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit(id):
    user = User.query.get_or_404(id)
    if request.method == 'POST':
        nuevo_nombre = request.form['nombre']
        nuevo_email = request.form['email']
        nueva_pass = request.form.get('passwordUser', '').strip()

        dup = User.query.filter_by(nombre=nuevo_nombre).first()
        if dup and dup.id != id:
            flash('Ese nombre ya está en uso.', 'danger')
            return render_template('users/edit.html', user=user)
        dup_email = User.query.filter_by(email=nuevo_email).first()
        if dup_email and dup_email.id != id:
            flash('Ese email ya está registrado.', 'danger')
            return render_template('users/edit.html', user=user)

        user.nombre = nuevo_nombre
        user.email = nuevo_email
        if nueva_pass:
            user.set_password(nueva_pass)
        db.session.commit()
        flash('Usuario actualizado.', 'success')
        return redirect(url_for('user.index'))
    return render_template('users/edit.html', user=user)

@bp.route('/detail/<int:id>')
@login_required
def detail(id):
    user = User.query.get_or_404(id)
    return render_template('users/detail.html', user=user)

@bp.route('/delete/<int:id>')
@login_required
def delete(id):
    user = User.query.get_or_404(id)
    db.session.delete(user)
    db.session.commit()
    flash('Usuario eliminado.', 'info')
    return redirect(url_for('user.index'))
