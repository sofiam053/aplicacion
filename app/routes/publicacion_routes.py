from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from app.models.publicacion import Publicacion
from app.models.etiqueta import Etiqueta
from app.models.users import User
from app import db

bp = Blueprint('publicacion', __name__, url_prefix='/publicaciones')

@bp.route('/')
@login_required
def index():
    data = Publicacion.query.all()
    return render_template('publicaciones/index.html', data=data)

@bp.route('/add', methods=['GET', 'POST'])
@login_required
def add():
    etiquetas = Etiqueta.query.all()
    usuarios = User.query.all()
    if request.method == 'POST':
        titulo = request.form['titulo'].strip()
        contenido = request.form['contenido'].strip()
        usuario_id = request.form['usuario_id']
        ids_etiquetas = request.form.getlist('etiquetas')
        pub = Publicacion(titulo=titulo, contenido=contenido, usuario_id=usuario_id)
        pub.etiquetas = Etiqueta.query.filter(Etiqueta.id.in_(ids_etiquetas)).all()
        db.session.add(pub)
        db.session.commit()
        flash('Publicación creada.', 'success')
        return redirect(url_for('publicacion.index'))
    return render_template('publicaciones/add.html', etiquetas=etiquetas, usuarios=usuarios)

@bp.route('/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit(id):
    pub = Publicacion.query.get_or_404(id)
    etiquetas = Etiqueta.query.all()
    usuarios = User.query.all()
    if request.method == 'POST':
        pub.titulo = request.form['titulo'].strip()
        pub.contenido = request.form['contenido'].strip()
        pub.usuario_id = request.form['usuario_id']
        ids_etiquetas = request.form.getlist('etiquetas')
        pub.etiquetas = Etiqueta.query.filter(Etiqueta.id.in_(ids_etiquetas)).all()
        db.session.commit()
        flash('Publicación actualizada.', 'success')
        return redirect(url_for('publicacion.index'))
    return render_template('publicaciones/edit.html', pub=pub, etiquetas=etiquetas, usuarios=usuarios)

@bp.route('/delete/<int:id>')
@login_required
def delete(id):
    pub = Publicacion.query.get_or_404(id)
    db.session.delete(pub)
    db.session.commit()
    flash('Publicación eliminada.', 'info')
    return redirect(url_for('publicacion.index'))

@bp.route('/detail/<int:id>')
@login_required
def detail(id):
    pub = Publicacion.query.get_or_404(id)
    return render_template('publicaciones/detail.html', pub=pub)
