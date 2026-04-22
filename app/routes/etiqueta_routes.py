from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from app.models.etiqueta import Etiqueta
from app import db

bp = Blueprint('etiqueta', __name__, url_prefix='/etiquetas')

@bp.route('/')
@login_required
def index():
    data = Etiqueta.query.all()
    return render_template('etiquetas/index.html', data=data)

@bp.route('/add', methods=['GET', 'POST'])
@login_required
def add():
    if request.method == 'POST':
        nombre = request.form['nombre'].strip()
        slug = request.form['slug'].strip().lower().replace(' ', '-')
        if Etiqueta.query.filter_by(slug=slug).first():
            flash('Ya existe una etiqueta con ese slug.', 'danger')
            return render_template('etiquetas/add.html')
        db.session.add(Etiqueta(nombre=nombre, slug=slug))
        db.session.commit()
        flash('Etiqueta creada.', 'success')
        return redirect(url_for('etiqueta.index'))
    return render_template('etiquetas/add.html')

@bp.route('/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit(id):
    etiqueta = Etiqueta.query.get_or_404(id)
    if request.method == 'POST':
        etiqueta.nombre = request.form['nombre'].strip()
        etiqueta.slug = request.form['slug'].strip().lower().replace(' ', '-')
        db.session.commit()
        flash('Etiqueta actualizada.', 'success')
        return redirect(url_for('etiqueta.index'))
    return render_template('etiquetas/edit.html', etiqueta=etiqueta)

@bp.route('/delete/<int:id>')
@login_required
def delete(id):
    etiqueta = Etiqueta.query.get_or_404(id)
    db.session.delete(etiqueta)
    db.session.commit()
    flash('Etiqueta eliminada.', 'info')
    return redirect(url_for('etiqueta.index'))
