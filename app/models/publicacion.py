from app import db
from app.models.etiqueta import publicacion_etiqueta

class Publicacion(db.Model):
    __tablename__ = 'publicaciones'
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), nullable=False)
    contenido = db.Column(db.Text, nullable=False)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=False)

    usuario = db.relationship('User', back_populates='publicaciones')
    etiquetas = db.relationship('Etiqueta', secondary=publicacion_etiqueta, back_populates='publicaciones')
