from datetime import datetime
from app import db, login_manager
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

@login_manager.user_loader
def load_user(user_id):
    return Petugas.query.get(int(user_id))

class Petugas(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False)
    password_hash = db.Column(db.String(128))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    posts = db.relationship('Post', backref='author', lazy='dynamic')

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Kategori(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    judul = db.Column(db.String(64), nullable=False)
    posts = db.relationship('Post', backref='kategori', lazy='dynamic')

class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    judul = db.Column(db.String(128), nullable=False)
    isi = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20), default='published') # draft, published
    kategori_id = db.Column(db.Integer, db.ForeignKey('kategori.id'), nullable=False)
    petugas_id = db.Column(db.Integer, db.ForeignKey('petugas.id'), nullable=False)
    galery = db.relationship('Galery', backref='post', uselist=False)

class Galery(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    post_id = db.Column(db.Integer, db.ForeignKey('post.id'), nullable=True)
    position = db.Column(db.Integer, default=0)
    status = db.Column(db.Integer, default=1) # 1 active, 0 inactive
    fotos = db.relationship('Foto', backref='galery', lazy='dynamic')
    judul = db.Column(db.String(128), nullable=True) # Optional title for standalone galleries

class Foto(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    galery_id = db.Column(db.Integer, db.ForeignKey('galery.id'), nullable=False)
    file = db.Column(db.String(256), nullable=False) # Filename
    judul = db.Column(db.String(128))

class Profile(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    judul = db.Column(db.String(128), nullable=False)
    isi = db.Column(db.Text, nullable=False)
    header_image = db.Column(db.String(256), nullable=True)
    map_image = db.Column(db.String(256), nullable=True)
    google_maps_embed = db.Column(db.Text, nullable=True) # New field for Google Maps Embed
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
