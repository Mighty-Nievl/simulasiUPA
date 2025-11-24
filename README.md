# Simulasi UPA PERADI - Panduan Instalasi dan Penggunaan

## 📋 Deskripsi

Aplikasi simulasi Ujian Profesi Advokat (UPA) PERADI dengan sistem gamifikasi. Berisi 200 soal pilihan ganda yang dibagi menjadi 20 sesi, dengan persyaratan 100% akurasi untuk melanjutkan ke sesi berikutnya.

## 🎯 Fitur Utama

- **200 Soal** mencakup 8 bidang hukum sesuai kisi-kisi PERADI
- **20 Sesi** dengan 10 soal per sesi
- **Sistem Gamifikasi**: Harus 100% benar untuk lanjut
- **Progress Tracking**: Melacak sesi yang sudah diselesaikan
- **Feedback Instan**: Menampilkan jawaban yang salah
- **Desain Modern**: UI/UX premium dengan animasi

## 📚 Distribusi Materi

- Hukum Acara Perdata: 60 soal (30%)
- Hukum Acara Pidana: 60 soal (30%)
- Hukum Acara PTUN: 20 soal (10%)
- Hukum Acara Mahkamah Konstitusi: 15 soal (7.5%)
- Hukum Perkawinan & Waris: 15 soal (7.5%)
- Hukum Organisasi Advokat & Kode Etik: 15 soal (7.5%)
- Hukum Kontrak/Perikatan: 10 soal (5%)
- Hukum Lainnya (HAM): 5 soal (2.5%)

## 🚀 Cara Instalasi

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Jalankan Server

```bash
python app.py
```

Server akan berjalan di `http://localhost:5000`

### 3. Buka Browser

Akses aplikasi di browser: `http://localhost:5000`

## 📖 Cara Penggunaan

### Memulai Ujian

1. Klik tombol **"Mulai Ujian"** di halaman utama
2. Anda akan disajikan 10 soal dari Sesi 1
3. Pilih jawaban untuk setiap soal (A, B, C, atau D)
4. Klik **"Kirim Jawaban"** setelah selesai

### Sistem Penilaian

- **Jika 100% Benar**: Anda akan lanjut ke sesi berikutnya
- **Jika Ada Salah**: Anda harus mengulang sesi yang sama
- Aplikasi akan menampilkan jawaban yang salah beserta kunci jawabannya

### Reset Progress

Klik tombol **"Reset Progress"** di halaman utama untuk memulai dari awal

## 🏗️ Struktur Proyek

```
simulasiUPA/
├── app.py                 # Flask backend
├── requirements.txt       # Python dependencies
├── bank_soal.json        # Database 200 soal
├── generate_questions.py # Script generator soal
├── static/
│   ├── index.html        # Frontend HTML
│   ├── style.css         # Styling
│   └── app.js            # Frontend JavaScript
└── README.md             # Dokumentasi
```

## 🔧 API Endpoints

### GET /api/session/:sessionId

Mengambil 10 soal untuk sesi tertentu

### POST /api/submit

Submit jawaban dan validasi

```json
{
  "session_id": 1,
  "answers": {
    "1": "A",
    "2": "B",
    ...
  }
}
```

### GET /api/progress

Mendapatkan progress pengguna

### POST /api/reset

Reset progress pengguna

## 💡 Tips Belajar

1. Fokus pada satu sesi sampai 100% benar
2. Pelajari jawaban yang salah sebelum mengulang
3. Catat materi yang sering salah untuk dipelajari lebih lanjut
4. Gunakan fitur reset untuk latihan ulang dari awal

## 📝 Catatan

- Data progress disimpan di memori server (hilang saat server restart)
- Untuk production, gunakan database untuk menyimpan progress
- Soal dapat dimodifikasi di file `bank_soal.json`

## 🎓 Tentang UPA PERADI

Ujian Profesi Advokat adalah ujian yang harus diikuti oleh calon advokat sebelum dapat berpraktik sebagai advokat di Indonesia, sesuai UU No. 18 Tahun 2003 tentang Advokat.

---
**© 2025 Simulasi UPA PERADI**
