from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from app.models.perfil import Perfil
from app.models.users import User
from app import db

bp = Blueprint('perfil', __name__, url_prefix='/perfiles')

@bp.route('/')
@login_required
def index():
    data = Perfil.query.join(User).all()
    return render_template('perfiles/index.html', data=data)

@bp.route('/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit(id):
    perfil = Perfil.query.get_or_404(id)
    if request.method == 'POST':
        perfil.bio = request.form['bio']
        db.session.commit()
        flash('Perfil actualizado.', 'success')
        return redirect(url_for('perfil.index'))
    return render_template('perfiles/edit.html', perfil=perfil)
