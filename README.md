# Automation Testing + Environment Staging

Proyek latihan implementasi automation testing menggunakan **Selenium + PyTest** dengan dukungan environment staging dan CI/CD via **GitHub Actions**.

---

## 1. Deskripsi Proyek

Proyek ini merupakan latihan terstruktur untuk mata kuliah **Implementasi dan Pengujian Perangkat Lunak** (25KD1502).  
Fokus utama:

- Setup environment test automation yang bersih dan terisolasi
- Pengelolaan variabel environment (`.env`)
- Deployment script otomasi ke staging melalui CI/CD
- Health check & verifikasi environment
- Dokumentasi setup yang lengkap

---

## 2. Teknologi yang Digunakan

| Komponen              | Teknologi                          |
|-----------------------|------------------------------------|
| Bahasa                | Python 3.11                        |
| Test Framework        | PyTest                             |
| Automation Library    | Selenium WebDriver                 |
| Environment Config    | python-dotenv                      |
| CI/CD                 | GitHub Actions                     |
| Browser (default)     | Google Chrome (headless)           |

---

## 3. Prasyarat (Prerequisites)

Sebelum memulai, pastikan sudah terinstal:

- **Python 3.10** atau lebih baru
- **Git**
- **Google Chrome** (versi terbaru)
- Akun **GitHub** (untuk CI/CD)

---

## 4. Langkah Instalasi

### 4.1 Clone Repository

```bash
git clone https://github.com/USERNAME/NAMA-REPO.git
cd NAMA-REPO
```

### 4.2 Setup Virtual Environment

```bash
# Buat virtual environment
python -m venv venv

# Aktifkan (Windows)
venv\Scripts\activate

# Aktifkan (macOS / Linux)
source venv/bin/activate
```

### 4.3 Instalasi Dependensi

```bash
pip install -r requirements.txt
```

### 4.4 Konfigurasi Environment

```bash
# Salin template menjadi file .env
cp .env.example .env

# Edit file .env sesuai environment Anda
# (gunakan text editor favorit)
```

Isi minimal yang perlu diubah di `.env`:

```env
BASE_URL=https://staging.aplikasi-anda.com
TEST_USER=user_uji@email.com
TEST_PASS=password_anda
BROWSER=chrome
HEADLESS=true
```

> **Peringatan:** Jangan pernah commit file `.env` ke Git!

---

## 5. Cara Menjalankan Test

### Menjalankan semua test

```bash
pytest -v
```

### Mode headless (disarankan di CI)

```bash
pytest -v --tb=short
```

### Menjalankan test tertentu

```bash
pytest tests/test_sample.py -v
```

### Menjalankan health check saja

```bash
python health_check.py
```

---

## 6. Struktur Folder

```text
.
├── .github/
│   └── workflows/
│       └── test.yml          # GitHub Actions workflow
├── tests/
│   ├── conftest.py           # Shared fixtures
│   └── test_sample.py        # Contoh test case
├── .env.example              # Template environment variables
├── .gitignore
├── health_check.py           # Script health check
├── requirements.txt
└── README.md
```

---

## 7. Environment Variables

| Variabel     | Wajib | Keterangan                                      | Contoh Nilai                      |
|--------------|-------|--------------------------------------------------|-----------------------------------|
| `BASE_URL`   | Ya    | URL aplikasi yang diuji                          | `https://staging.example.com`     |
| `TEST_USER`  | Ya    | Username / email untuk login uji                 | `testuser@example.com`            |
| `TEST_PASS`  | Ya    | Password untuk login uji                         | `PasswordRahasia123!`             |
| `BROWSER`    | Tidak | Browser yang digunakan (`chrome`/`firefox`/`edge`)| `chrome`                          |
| `HEADLESS`   | Tidak | Mode tanpa GUI (`true`/`false`)                  | `true`                            |

Di GitHub Actions, nilai sensitif disimpan di **Settings → Secrets and variables → Actions**.

---

## 8. CI/CD (GitHub Actions)

Workflow otomatis berjalan saat:

- Push ke branch `main` atau `develop`
- Pull Request ke branch `main` atau `develop`

### Setup Secrets di GitHub

1. Buka repository → **Settings**
2. Pilih **Secrets and variables** → **Actions**
3. Klik **New repository secret**, lalu tambahkan:

| Name        | Value                          |
|-------------|--------------------------------|
| `BASE_URL`  | URL staging aplikasi Anda      |
| `TEST_USER` | Username uji                   |
| `TEST_PASS` | Password uji                   |

Setelah secrets diisi dan kode di-push, pipeline akan otomatis berjalan.  
Lihat hasilnya di tab **Actions**.

---

## 9. Troubleshooting

| Masalah                                      | Penyebab                              | Solusi                                                                 |
|----------------------------------------------|---------------------------------------|------------------------------------------------------------------------|
| `SessionNotCreatedException` / ChromeDriver mismatch | Versi Chrome ≠ ChromeDriver          | Gunakan `webdriver-manager` (sudah termasuk di requirements) atau update ChromeDriver |
| `ModuleNotFoundError`                        | Dependency belum terinstal / venv tidak aktif | Aktifkan venv → `pip install -r requirements.txt`                      |
| Pipeline gagal di CI                         | Secrets belum di-set                  | Isi `BASE_URL`, `TEST_USER`, `TEST_PASS` di GitHub Secrets             |
| Test gagal karena aplikasi tidak reachable   | `BASE_URL` salah / aplikasi down      | Jalankan `python health_check.py` terlebih dahulu                      |
| `.env` ter-commit ke Git                     | Lupa menambahkan ke `.gitignore`      | Hapus dari history (`git rm --cached .env`) dan pastikan ada di `.gitignore` |

---

## 10. Referensi

- [Selenium Documentation](https://www.selenium.dev/documentation/)
- [PyTest Documentation](https://docs.pytest.org/)
- [GitHub Actions Secrets](https://docs.github.com/en/actions/security-guides/using-secrets-in-github-actions)
- [Python-dotenv](https://pypi.org/project/python-dotenv/)
- [The Twelve-Factor App – Config](https://12factor.net/config)

---

## Author

**Nama** : [Isi Nama Lengkap Anda]  
**NIM**  : [Isi NIM Anda]  
**Kelas**: [Isi Kelas Anda]  
**Mata Kuliah**: Implementasi dan Pengujian Perangkat Lunak (25KD1502)  
**Institusi**: STMIK Bandung
