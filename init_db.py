from app import create_app, db
from app.models import Petugas, Profile, Kategori

app = create_app()

with app.app_context():
    db.create_all()
    
    # Create default admin if not exists
    if not Petugas.query.filter_by(username='admin').first():
        admin = Petugas(username='admin')
        admin.set_password('admin123')
        db.session.add(admin)
        print("Admin user created: admin / admin123")
    
    # Create default profile if not exists
    if not Profile.query.first():
        profile = Profile(judul='SMK Indonesia Digital', isi='Maju seiring perkembangan digital. Mencetak generasi unggul dan berkarakter.')
        db.session.add(profile)
        print("Default profile created")

    # Create default categories
    cats = ['Informasi Terkini', 'Agenda Sekolah', 'Prestasi']
    for c in cats:
        if not Kategori.query.filter_by(judul=c).first():
            db.session.add(Kategori(judul=c))
            print(f"Category {c} created")

    db.session.commit()
    print("Database initialized!")
