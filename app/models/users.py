from flask_login import UserMixin
from app import db
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

class User(db.Model, UserMixin):
    __tablename__ = 'usuarios'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), unique=True, nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    passwordUser = db.Column(db.String(256), nullable=False)
    creado_en = db.Column(db.DateTime, default=datetime.utcnow)

    perfil = db.relationship('Perfil', back_populates='usuario', uselist=False, cascade='all, delete-orphan')
    publicaciones = db.relationship('Publicacion', back_populates='usuario', lazy='dynamic', cascade='all, delete-orphan')

    def get_id(self):
        return str(self.id)

    def set_password(self, password):
        self.passwordUser = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.passwordUser, password)

    def to_dict(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "email": self.email,
            "creado_en": self.creado_en.strftime('%Y-%m-%d %H:%M')
        }
