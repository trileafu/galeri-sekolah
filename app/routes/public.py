from flask import Blueprint, render_template
from app.models import Post, Galery, Profile, Kategori

bp = Blueprint('public', __name__)

@bp.route('/')
def index():
    # Fetch latest info and agenda separately
    # Assuming 'Agenda' category exists. If not, we might need a more robust way.
    # For now, let's filter by category name containing 'Agenda' for agenda, and others for info.
    
    agenda_posts = Post.query.join(Kategori).filter(Post.status=='published', Kategori.judul.ilike('%Agenda%')).order_by(Post.created_at.desc()).limit(3).all()
    
    info_posts = Post.query.join(Kategori).filter(Post.status=='published', ~Kategori.judul.ilike('%Agenda%')).order_by(Post.created_at.desc()).limit(3).all()

    galleries = Galery.query.filter_by(status=1).limit(6).all()
    profile = Profile.query.first()
    return render_template('public/index.html', agenda_posts=agenda_posts, info_posts=info_posts, galleries=galleries, profile=profile)

@bp.route('/galeri')
def galeri():
    galleries = Galery.query.filter_by(status=1).all()
    return render_template('public/galeri.html', galleries=galleries)

@bp.route('/galeri/<int:id>')
def galeri_detail(id):
    galery = Galery.query.get_or_404(id)
    return render_template('public/galeri_detail.html', galery=galery)

@bp.route('/post/<int:id>')
def post_detail(id):
    post = Post.query.get_or_404(id)
    return render_template('public/post_detail.html', post=post)
