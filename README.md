# Website Galeri Sekolah - UKK 2023

## Deskripsi
Aplikasi ini dibangun sebagai penyelesaian tugas **Ujian Kompetensi Keahlian (UKK) Tahun 2023**. Aplikasi ini berfungsi sebagai portal informasi digital dan galeri dokumentasi kegiatan sekolah berbasis web (Client-Server).

Aplikasi ini dirancang dengan antarmuka modern dan responsif, serta sistem manajemen konten yang mudah digunakan oleh administrator.

## Fitur Utama

### 🌐 Halaman Publik (Pengunjung/Guest)
*   **Beranda (Homepage)**:
    *   **Hero Section**: Sambutan dengan gambar latar belakang dinamis.
    *   **Agenda Sekolah**: Bagian khusus untuk menampilkan jadwal kegiatan mendatang.
    *   **Informasi Terkini**: Menampilkan berita dan prestasi sekolah.
    *   **Peta Sekolah**: Integrasi Google Maps untuk lokasi sekolah.
*   **Galeri Foto**: Menampilkan daftar album kegiatan sekolah.
*   **Detail Galeri**: Melihat seluruh koleksi foto dalam sebuah album tertentu.
*   **Detail Berita**: Halaman baca untuk artikel berita atau agenda lengkap.

### 🔐 Halaman Admin (Administrator)
*   **Dashboard**: Ringkasan statistik data.
*   **Manajemen Profil Sekolah**:
    *   Mengubah Nama Sekolah dan Sambutan.
    *   Mengganti Foto Header Homepage.
    *   Mengatur Peta Sekolah (Upload Gambar atau Embed Google Maps).
*   **Manajemen Kategori**: Menambah, mengubah, dan menghapus kategori (misal: Agenda, Prestasi, Berita).
*   **Manajemen Postingan**:
    *   CRUD (Create, Read, Update, Delete) untuk Berita dan Agenda.
    *   Status Draft/Published.
*   **Manajemen Galeri**:
    *   Membuat Album baru.
    *   **Multi-upload**: Mengunggah banyak foto sekaligus dalam satu album.
    *   Menghapus foto spesifik dalam album.

## Spesifikasi Teknis
Aplikasi ini dibuat sesuai dengan batasan teknis (tanpa framework JS berat/Laravel) namun tetap mengutamakan estetika dan fungsionalitas.

*   **Bahasa Pemrograman**: Python 3.x
*   **Framework Backend**: Flask (Microframework)
*   **Database**: SQLite (Relational Database Management System)
*   **Frontend**: HTML5, Jinja2 Template Engine
*   **Styling**: TailwindCSS (via CDN)
*   **Autentikasi**: Flask-Login

## Struktur Database
*   **Petugas**: Data administrator.
*   **Profile**: Informasi profil sekolah, header, dan peta.
*   **Kategori**: Pengelompokan postingan.
*   **Post**: Data berita dan agenda.
*   **Galery**: Data album foto.
*   **Foto**: Data file gambar yang berelasi dengan Galery.

## Cara Instalasi dan Menjalankan

1.  **Persiapan Lingkungan**:
    Pastikan Python 3 sudah terinstal di komputer Anda.

2.  **Masuk ke Direktori Project**:
    ```bash
    cd galeri-sekolah-flask
    ```

3.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Inisialisasi Database**:
    Jalankan perintah ini untuk membuat database dan user admin default.
    ```bash
    python init_db.py
    ```

5.  **Jalankan Aplikasi**:
    ```bash
    python run.py
    ```

6.  **Akses Aplikasi**:
    Buka browser dan kunjungi: `http://localhost:5000`

## Akun Default
Untuk masuk ke halaman admin (`/auth/login`):
*   **Username**: `admin`
*   **Password**: `admin123`

---
*Dikembangkan untuk simulasi Ujian Kompetensi Keahlian (UKK) Teknik Komputer dan Jaringan / Rekayasa Perangkat Lunak.*
