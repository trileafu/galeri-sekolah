from flask import Blueprint, render_template, redirect, url_for, flash, request, current_app
from flask_login import login_required, current_user
from app.models import Post, Galery, Foto, Kategori, Profile, Petugas
from app import db
import os
from werkzeug.utils import secure_filename

bp = Blueprint('admin', __name__)

@bp.route('/')
@login_required
def dashboard():
    return render_template('admin/dashboard.html')

@bp.route('/profile', methods=['GET', 'POST'])
@login_required
def profile_edit():
    profile = Profile.query.first()
    if not profile:
        profile = Profile(judul='SMK Indonesia Digital', isi='Default content')
        db.session.add(profile)
        db.session.commit()
    
    if request.method == 'POST':
        profile.judul = request.form['judul']
        profile.isi = request.form['isi']
        profile.google_maps_embed = request.form['google_maps_embed']
        
        file = request.files.get('header_image')
        if file and file.filename:
            filename = secure_filename(file.filename)
            file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], filename))
            profile.header_image = filename
            
        map_file = request.files.get('map_image')
        if map_file and map_file.filename:
            filename = secure_filename(map_file.filename)
            map_file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], filename))
            profile.map_image = filename
            
        db.session.commit()
        flash('Profile updated')
        return redirect(url_for('admin.profile_edit'))
        
    return render_template('admin/profile.html', profile=profile)

# --- Kategori CRUD ---
@bp.route('/kategori', methods=['GET', 'POST'])
@login_required
def kategori_index():
    if request.method == 'POST':
        judul = request.form['judul']
        k = Kategori(judul=judul)
        db.session.add(k)
        db.session.commit()
        flash('Kategori added')
    kategoris = Kategori.query.all()
    return render_template('admin/kategori.html', kategoris=kategoris)

@bp.route('/kategori/delete/<int:id>')
@login_required
def kategori_delete(id):
    k = Kategori.query.get_or_404(id)
    db.session.delete(k)
    db.session.commit()
    flash('Kategori deleted')
    return redirect(url_for('admin.kategori_index'))

# --- Post CRUD ---
@bp.route('/posts')
@login_required
def post_index():
    posts = Post.query.all()
    return render_template('admin/post_index.html', posts=posts)

@bp.route('/posts/create', methods=['GET', 'POST'])
@login_required
def post_create():
    if request.method == 'POST':
        judul = request.form['judul']
        isi = request.form['isi']
        kategori_id = request.form['kategori_id']
        status = request.form['status']
        
        post = Post(judul=judul, isi=isi, kategori_id=kategori_id, status=status, author=current_user)
        db.session.add(post)
        db.session.commit()
        flash('Post created')
        return redirect(url_for('admin.post_index'))
        
    kategoris = Kategori.query.all()
    return render_template('admin/post_form.html', kategoris=kategoris)

@bp.route('/posts/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def post_edit(id):
    post = Post.query.get_or_404(id)
    if request.method == 'POST':
        post.judul = request.form['judul']
        post.isi = request.form['isi']
        post.kategori_id = request.form['kategori_id']
        post.status = request.form['status']
        db.session.commit()
        flash('Post updated')
        return redirect(url_for('admin.post_index'))
        
    kategoris = Kategori.query.all()
    return render_template('admin/post_form.html', post=post, kategoris=kategoris)

@bp.route('/posts/delete/<int:id>')
@login_required
def post_delete(id):
    post = Post.query.get_or_404(id)
    db.session.delete(post)
    db.session.commit()
    flash('Post deleted')
    return redirect(url_for('admin.post_index'))

# --- Galery CRUD ---
@bp.route('/galery')
@login_required
def galery_index():
    galeries = Galery.query.all()
    return render_template('admin/galery_index.html', galeries=galeries)

@bp.route('/galery/create', methods=['GET', 'POST'])
@login_required
def galery_create():
    if request.method == 'POST':
        judul = request.form['judul']
        galery = Galery(judul=judul)
        db.session.add(galery)
        db.session.commit()
        
        # Handle photos
        files = request.files.getlist('photos')
        for file in files:
            if file and file.filename:
                filename = secure_filename(file.filename)
                file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], filename))
                foto = Foto(galery=galery, file=filename)
                db.session.add(foto)
        db.session.commit()
        flash('Galery created')
        return redirect(url_for('admin.galery_index'))
    return render_template('admin/galery_form.html')

@bp.route('/galery/delete/<int:id>')
@login_required
def galery_delete(id):
    galery = Galery.query.get_or_404(id)
    # Delete files? For now just DB record
    db.session.delete(galery)
    db.session.commit()
    flash('Galery deleted')
    return redirect(url_for('admin.galery_index'))

@bp.route('/galeri/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def galeri_edit(id):
    galery = Galery.query.get_or_404(id)
    if request.method == 'POST':
        galery.judul = request.form['judul']
        
        # Handle new photos
        files = request.files.getlist('photos')
        for file in files:
            if file and file.filename:
                filename = secure_filename(file.filename)
                file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], filename))
                foto = Foto(galery=galery, file=filename)
                db.session.add(foto)
        
        db.session.commit()
        flash('Galery updated')
        return redirect(url_for('admin.galery_index'))
    return render_template('admin/galery_edit.html', galery=galery)

@bp.route('/foto/delete/<int:id>')
@login_required
def foto_delete(id):
    foto = Foto.query.get_or_404(id)
    galery_id = foto.galery_id
    # Optionally delete file from disk
    # os.remove(os.path.join(current_app.config['UPLOAD_FOLDER'], foto.file))
    db.session.delete(foto)
    db.session.commit()
    flash('Photo deleted')
    return redirect(url_for('admin.galeri_edit', id=galery_id))
