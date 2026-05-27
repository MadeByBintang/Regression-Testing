# Regression Testing - AutomationExercise.com
> Tugas Akhir Mata Kuliah Pengujian dan Penjaminan Kualitas Perangkat Lunak (PPKPL)  
> Menggunakan Python + Selenium WebDriver

---

## Tentang Project Ini

Jadi project ini dibuat buat ngetes website [automationexercise.com](https://automationexercise.com/) — sebuah e-commerce yang emang khusus buat latihan automation testing. Saya pake Selenium karena itu yang paling banyak dipake di industri, dan Python karena syntaxnya lebih clean dibanding Java.

Pola yang saya pake adalah **Page Object Model (POM)** — intinya biar kode test gak campur aduk sama kode navigasi browser. Kalau ada element di website yang berubah, tinggal ubah di satu tempat aja (di file page-nya), bukan di tiap test.

---

## Apa Itu Regression Testing?

Regression testing itu pengujian ulang yang dilakukan setelah ada perubahan di kode — entah itu bug fix, fitur baru, atau refactor — buat mastiin yang tadinya udah jalan tetep jalan dan gak ada yang "ikutan rusak".

**Sumber referensi yang saya pake:**
- [DataCamp - Regression Testing Guide](https://www.datacamp.com/tutorial/regression-testing)
- [GeeksForGeeks - Software Engineering: Regression Testing](https://www.geeksforgeeks.org/software-engineering/software-engineering-regression-testing/)

### Kelebihan
1. Bisa deteksi bug yang "sembunyi" setelah ada perubahan kode
2. Kalau udah diotomasi, bisa dijalanin kapanpun tanpa effort tambahan
3. Cocok buat CI/CD pipeline — jadi setiap push ke repo langsung dites otomatis
4. Developer jadi lebih pede kalau mau refactor kode

### Kekurangan
1. Butuh waktu buat bikin dan maintain test-nya — apalagi kalau UI website sering berubah
2. Kalau testnya gak dibuat bener, hasilnya bisa misleading (false positive/negative)
3. Untuk sistem yang gede, ngejalanin semua test bisa makan waktu lama banget
4. Cukup sensitif sama perubahan environment (versi browser, OS, resolusi, dll)

---

## Test Cases

### 🟢 Positif (20 Test)

| No | Test Scenario | TestCase_ID | Test Case Description | Pre-Condition | Test Case Step | Expected Result | Actual Result | Status |
|----|--------------|-------------|----------------------|---------------|----------------|-----------------|---------------|--------|
| 1 | Register | TC_REG_01_POS | Memastikan pengguna dapat mendaftarkan akun baru dengan data yang valid | Pengguna belum memiliki akun di sistem | 1. Buka halaman Login/Register<br>2. Masukkan nama lengkap valid<br>3. Masukkan email baru yang belum terdaftar<br>4. Klik tombol "Signup"<br>5. Isi form detail akun (password, tanggal lahir, alamat)<br>6. Klik "Create Account" | Akun berhasil dibuat dan muncul pesan "Account Created!" | Akun berhasil dibuat dan muncul pesan "Account Created!" | Passed |
| 2 | Login | TC_LGN_01_POS | Memastikan pengguna dapat login menggunakan email dan password yang valid | Pengguna sudah memiliki akun terdaftar | 1. Buka halaman Login<br>2. Masukkan email yang terdaftar<br>3. Masukkan password yang benar<br>4. Klik tombol "Login" | Pengguna berhasil login dan nama tampil di navbar | Pengguna berhasil login dan nama tampil di navbar | Passed |
| 3 | Logout | TC_LGOUT_01_POS | Memastikan pengguna dapat logout dari akun dengan berhasil | Pengguna sudah dalam kondisi login | 1. Pastikan pengguna sudah login<br>2. Klik tombol "Logout" di navbar | Pengguna berhasil logout dan diarahkan ke halaman Login | Pengguna berhasil logout dan diarahkan ke halaman Login | Passed |
| 4 | Search | TC_SRCH_01_POS | Memastikan fitur pencarian menampilkan produk sesuai kata kunci yang valid | Pengguna berada di halaman All Products | 1. Buka halaman All Products<br>2. Masukkan kata kunci "dress" pada kolom pencarian<br>3. Klik tombol "Search" | Hasil pencarian menampilkan produk yang mengandung kata "dress" | Hasil pencarian menampilkan produk yang mengandung kata "dress" | Passed |
| 5 | Cart | TC_CART_01_POS | Memastikan pengguna dapat menambahkan produk ke keranjang belanja | Pengguna berada di halaman produk | 1. Buka halaman All Products<br>2. Klik tombol "Add to Cart" pada produk pertama<br>3. Klik "Continue Shopping"<br>4. Navigasi ke halaman Cart | Produk berhasil ditambahkan dan muncul di halaman Cart | Produk berhasil ditambahkan dan muncul di halaman Cart | Passed |
| 6 | Product | TC_PRD_01_POS | Memastikan halaman detail produk menampilkan informasi produk dengan lengkap dan benar | Pengguna berada di halaman All Products | 1. Buka halaman All Products<br>2. Klik link "View Product" pada produk pertama | Halaman detail produk ditampilkan beserta nama, harga, dan kategori produk | Halaman detail produk ditampilkan beserta nama, harga, dan kategori produk | Passed |
| 7 | Navigation | TC_NAV_01_POS | Memastikan navigasi ke halaman All Products berhasil melalui navbar | Pengguna berada di halaman utama | 1. Buka halaman utama<br>2. Klik menu "Products" di navbar | Halaman All Products berhasil dibuka dan menampilkan daftar produk | Halaman All Products berhasil dibuka dan menampilkan daftar produk | Passed |
| 8 | Navigation | TC_NAV_02_POS | Memastikan halaman utama (Homepage) dapat diakses dengan sukses | Tidak ada | 1. Buka URL https://automationexercise.com | Halaman utama berhasil dimuat, logo dan konten tampil | Halaman utama berhasil dimuat, logo dan konten tampil | Passed |
| 9 | Contact Us | TC_CONT_01_POS | Memastikan pengguna dapat mengirim pesan melalui form Contact Us dengan data yang valid | Pengguna berada di halaman Contact Us | 1. Buka halaman Contact Us<br>2. Isi field Nama<br>3. Isi field Email<br>4. Isi field Subject<br>5. Isi field Message<br>6. Klik tombol "Submit" | Pesan berhasil terkirim dan muncul notifikasi sukses | Pesan berhasil terkirim dan muncul notifikasi sukses | Passed |
| 10 | Category | TC_CAT_01_POS | Memastikan halaman kategori Women menampilkan produk yang sesuai | Pengguna berada di halaman utama | 1. Klik menu kategori "Women" di sidebar<br>2. Klik sub-kategori "Dress" | Halaman kategori Women/Dress terbuka dan menampilkan produk | Halaman kategori Women/Dress terbuka dan menampilkan produk | Passed |
| 11 | Category | TC_CAT_02_POS | Memastikan halaman kategori Men menampilkan produk yang sesuai | Pengguna berada di halaman utama | 1. Klik menu kategori "Men" di sidebar<br>2. Klik sub-kategori "T-Shirts" | Halaman kategori Men/T-Shirts terbuka dan menampilkan produk | Halaman kategori Men/T-Shirts terbuka dan menampilkan produk | Passed |
| 12 | Navigation | TC_NAV_03_POS | Memastikan halaman Test Cases dapat diakses melalui navbar | Pengguna berada di halaman utama | 1. Buka halaman utama<br>2. Klik menu "Test Cases" di navbar | Halaman Test Cases berhasil dibuka | Halaman Test Cases berhasil dibuka | Passed |
| 13 | Newsletter | TC_NEWS_01_POS | Memastikan pengguna dapat subscribe newsletter dengan email valid dari footer | Pengguna berada di halaman utama | 1. Scroll ke bagian footer halaman<br>2. Masukkan email valid pada kolom subscribe<br>3. Klik tombol "Subscribe" | Muncul pesan sukses "You have been successfully subscribed!" | Muncul pesan sukses "You have been successfully subscribed!" | Passed |
| 14 | Cart | TC_CART_02_POS | Memastikan pengguna dapat menghapus produk dari keranjang belanja | Terdapat minimal 1 produk di dalam Cart | 1. Buka halaman Cart<br>2. Klik tombol "X" (delete) pada produk pertama | Produk berhasil dihapus dan jumlah item di Cart berkurang | Produk berhasil dihapus dan jumlah item di Cart berkurang | Passed |
| 15 | Cart | TC_CART_03_POS | Memastikan jumlah item di cart bertambah saat menambahkan lebih dari satu produk | Pengguna berada di halaman All Products | 1. Tambahkan produk pertama ke Cart<br>2. Tutup modal, kembali ke halaman produk<br>3. Tambahkan produk kedua ke Cart<br>4. Buka halaman Cart | Cart menampilkan 2 item yang berbeda | Cart menampilkan 2 item yang berbeda | Passed |
| 16 | Checkout | TC_CHCK_01_POS | Memastikan pengguna dapat mengakses proses Checkout setelah produk ada di Cart | Terdapat minimal 1 produk di dalam Cart | 1. Buka halaman Cart<br>2. Klik tombol "Proceed To Checkout" | Modal login/register atau halaman Checkout berhasil ditampilkan | Modal login/register atau halaman Checkout berhasil ditampilkan | Passed |
| 17 | Navigation | TC_NAV_04_POS | Memastikan title halaman utama sesuai dengan yang diharapkan | Tidak ada | 1. Buka URL https://automationexercise.com | Title halaman mengandung teks "Automation Exercise" | Title halaman mengandung teks "Automation Exercise" | Passed |
| 18 | Contact Us | TC_CONT_02_POS | Memastikan halaman Contact Us dapat diakses dan form tersedia | Pengguna berada di halaman utama | 1. Klik menu "Contact Us" di navbar | Halaman Contact Us terbuka dan form pengisian tampil dengan lengkap | Halaman Contact Us terbuka dan form pengisian tampil dengan lengkap | Passed |
| 19 | Newsletter | TC_NEWS_02_POS | Memastikan subscribe newsletter dapat dilakukan dari halaman Products | Pengguna berada di halaman All Products | 1. Buka halaman All Products<br>2. Scroll ke bagian footer<br>3. Masukkan email valid<br>4. Klik tombol "Subscribe" | Muncul pesan sukses subscribe newsletter | Muncul pesan sukses subscribe newsletter | Passed |
| 20 | Navigation | TC_NAV_05_POS | Memastikan semua link utama di navbar berfungsi dengan benar | Pengguna berada di halaman utama | 1. Klik "Products" → verifikasi URL<br>2. Kembali ke home, klik "Cart" → verifikasi URL<br>3. Kembali ke home, klik "Signup/Login" → verifikasi URL | Setiap link navbar mengarahkan ke halaman yang sesuai | Setiap link navbar mengarahkan ke halaman yang sesuai | Passed |

---

### 🔴 Negatif (20 Test)

| No | Test Scenario | TestCase_ID | Test Case Description | Pre-Condition | Test Case Step | Expected Result | Actual Result | Status |
|----|--------------|-------------|----------------------|---------------|----------------|-----------------|---------------|--------|
| 1 | Login | TC_LGN_01_NEG | Memastikan sistem menolak login dengan email yang tidak terdaftar | Tidak ada | 1. Buka halaman Login<br>2. Masukkan email yang belum terdaftar<br>3. Masukkan password sembarang<br>4. Klik tombol "Login" | Muncul pesan error, pengguna tidak dapat masuk | Muncul pesan error, pengguna tidak dapat masuk | Passed |
| 2 | Login | TC_LGN_02_NEG | Memastikan sistem menolak login dengan password yang salah | Pengguna memiliki akun terdaftar | 1. Buka halaman Login<br>2. Masukkan email yang terdaftar<br>3. Masukkan password yang salah<br>4. Klik tombol "Login" | Muncul pesan error "Your email or password is incorrect!", login gagal | Muncul pesan error, login gagal | Passed |
| 3 | Register | TC_REG_01_NEG | Memastikan sistem menolak registrasi dengan email yang sudah terdaftar | Terdapat akun dengan email yang sama di sistem | 1. Buka halaman Login/Register<br>2. Masukkan nama<br>3. Masukkan email yang sudah terdaftar<br>4. Klik tombol "Signup" | Muncul pesan error "Email Address already exist!", registrasi gagal | Muncul pesan error, registrasi gagal | Passed |
| 4 | Register | TC_REG_02_NEG | Memastikan sistem menolak registrasi saat semua field dikosongkan | Tidak ada | 1. Buka halaman Login/Register<br>2. Kosongkan semua field nama dan email<br>3. Klik tombol "Signup" | Form tidak tersubmit, muncul validasi HTML5 pada field yang kosong | Form tidak tersubmit, muncul validasi | Passed |
| 5 | Search | TC_SRCH_01_NEG | Memastikan sistem menampilkan hasil kosong saat kata kunci tidak ditemukan | Pengguna berada di halaman All Products | 1. Buka halaman All Products<br>2. Masukkan kata kunci yang tidak ada (contoh: "xyzproductnotexist")<br>3. Klik tombol "Search" | Tidak ada produk yang ditampilkan | Tidak ada produk yang ditampilkan | Passed |
| 6 | Contact Us | TC_CONT_01_NEG | Memastikan form Contact Us tidak dapat disubmit saat field wajib dikosongkan | Pengguna berada di halaman Contact Us | 1. Buka halaman Contact Us<br>2. Biarkan semua field kosong<br>3. Klik tombol "Submit" | Form tidak tersubmit, muncul validasi pada field wajib, tidak ada pesan sukses | Form tidak tersubmit, muncul validasi | Passed |
| 7 | Login | TC_LGN_03_NEG | Memastikan sistem menolak login dengan format email yang tidak valid | Tidak ada | 1. Buka halaman Login<br>2. Masukkan email tanpa format valid (tanpa "@")<br>3. Masukkan password<br>4. Klik tombol "Login" | Browser menampilkan validasi format email, login tidak diproses | Validasi format email ditampilkan, login gagal | Passed |
| 8 | Login | TC_LGN_04_NEG | Memastikan sistem menolak login saat semua field dikosongkan | Tidak ada | 1. Buka halaman Login<br>2. Kosongkan field Email dan Password<br>3. Klik tombol "Login" | Form tidak tersubmit, muncul validasi HTML5, pengguna tidak dapat login | Validasi HTML5 muncul, login tidak terjadi | Passed |
| 9 | Newsletter | TC_NEWS_01_NEG | Memastikan sistem menolak subscribe newsletter dengan format email tidak valid | Pengguna berada di halaman utama | 1. Scroll ke bagian footer<br>2. Masukkan teks bukan email (contoh: "bukan-email")<br>3. Klik tombol "Subscribe" | Browser menampilkan validasi format email, subscribe gagal | Validasi format email muncul, subscribe tidak berhasil | Passed |
| 10 | Login | TC_LGN_05_NEG | Memastikan sistem menolak login saat field password dikosongkan | Tidak ada | 1. Buka halaman Login<br>2. Masukkan email valid<br>3. Kosongkan field Password<br>4. Klik tombol "Login" | Muncul validasi HTML5 pada field password, login tidak diproses | Validasi password muncul, login tidak terjadi | Passed |
| 11 | Register | TC_REG_03_NEG | Memastikan sistem menolak registrasi saat field nama dikosongkan | Tidak ada | 1. Buka halaman Login/Register<br>2. Kosongkan field Nama<br>3. Isi field Email dengan email valid baru<br>4. Klik tombol "Signup" | Muncul validasi HTML5 pada field nama, registrasi tidak diproses | Validasi nama muncul, registrasi tidak terjadi | Passed |
| 12 | Cart | TC_CART_01_NEG | Memastikan halaman Cart menampilkan kondisi kosong saat tidak ada produk | Cart dalam kondisi kosong | 1. Langsung buka halaman Cart (/view_cart)<br>2. Amati kondisi halaman | Halaman Cart menampilkan pesan cart kosong, tombol Checkout tidak berfungsi | Halaman Cart menampilkan kondisi kosong | Passed |
| 13 | Search | TC_SRCH_02_NEG | Memastikan sistem menangani pencarian dengan input kosong tanpa error | Pengguna berada di halaman All Products | 1. Buka halaman All Products<br>2. Kosongkan field pencarian<br>3. Klik tombol "Search" | Sistem tidak mengalami error atau crash, halaman tetap berjalan normal | Sistem tidak error, halaman tetap normal | Passed |
| 14 | Newsletter | TC_NEWS_02_NEG | Memastikan sistem menolak subscribe newsletter saat email dikosongkan | Pengguna berada di halaman utama | 1. Scroll ke bagian footer<br>2. Kosongkan field email subscribe<br>3. Klik tombol "Subscribe" | Muncul validasi HTML5, subscribe tidak diproses | Validasi muncul, subscribe tidak berhasil | Passed |
| 15 | Navigation | TC_NAV_01_NEG | Memastikan sistem mengarahkan ulang pengguna saat mengakses halaman yang memerlukan login | Pengguna tidak sedang login | 1. Langsung akses URL /my_account tanpa login | Pengguna diarahkan ke halaman Login atau halaman lain yang sesuai | Pengguna diarahkan ke halaman yang sesuai | Passed |
| 16 | Register | TC_REG_04_NEG | Memastikan sistem menolak registrasi dengan format email tanpa domain yang valid | Tidak ada | 1. Buka halaman Login/Register<br>2. Masukkan nama valid<br>3. Masukkan email tanpa domain (contoh: "user@")<br>4. Klik tombol "Signup" | Browser menampilkan validasi format email, registrasi tidak diproses | Validasi format email muncul, registrasi gagal | Passed |
| 17 | Login | TC_LGN_06_NEG | Memastikan sistem menolak login dengan email yang mengandung spasi | Tidak ada | 1. Buka halaman Login<br>2. Masukkan email dengan spasi (contoh: "  test @mail.com  ")<br>3. Masukkan password<br>4. Klik tombol "Login" | Login gagal karena format email mengandung spasi tidak valid | Login gagal, pengguna tidak masuk ke sistem | Passed |
| 18 | Contact Us | TC_CONT_02_NEG | Memastikan form Contact Us tidak tersubmit saat field Subject dikosongkan | Pengguna berada di halaman Contact Us | 1. Buka halaman Contact Us<br>2. Isi field Nama, Email, dan Message<br>3. Kosongkan field Subject<br>4. Klik tombol "Submit" | Muncul validasi pada field Subject, pesan tidak terkirim | Validasi Subject muncul, form tidak tersubmit | Passed |
| 19 | Login | TC_LGN_07_NEG | Memastikan sistem aman dari serangan SQL Injection pada field login | Tidak ada | 1. Buka halaman Login<br>2. Masukkan SQL injection pada field email (contoh: "'; DROP TABLE users;--")<br>3. Masukkan password sembarang<br>4. Klik tombol "Login" | Sistem menolak input, login gagal, aplikasi tetap berjalan normal tanpa crash | Login gagal, aplikasi tetap aman dan berjalan normal | Passed |
| 20 | Navigation | TC_NAV_02_NEG | Memastikan sistem menangani akses ke URL yang tidak valid dengan benar | Tidak ada | 1. Akses URL yang tidak ada (contoh: /halaman_tidak_ada_12345) | Sistem menampilkan halaman error yang sesuai atau redirect, tidak blank/crash | Sistem menampilkan halaman yang sesuai, tidak crash | Passed |

---

## Setup & Cara Jalanin

### Yang Dibutuhin
- Python 3.10+ (saya pake 3.13)
- Brave Browser (yang pake Chrome juga bisa, tinggal hapus `binary_location` di conftest.py)
- Koneksi internet (buat akses automationexercise.com)

### Install

```bash
# clone dulu
git clone https://github.com/MadeByBintang/Regression-Testing.git
cd Regression-Testing

# optional tapi recommended: bikin virtual environment
python -m venv venv
venv\Scripts\activate  # Windows

# install dependencies
pip install -r requirements.txt
```

### Jalanin Testnya

```bash
# jalanin semua (40 test)
python -m pytest tests/ -v

# test positif aja
python -m pytest tests/test_positive_scenarios.py -v

# test negatif aja
python -m pytest tests/test_negative_scenarios.py -v

# generate laporan HTML
python -m pytest tests/ -v --html=reports/report.html --self-contained-html

# jalanin 1 test spesifik buat debugging
python -m pytest tests/test_positive_scenarios.py::TestPositiveScenarios::test_TC_POS_001_register_new_user -v -s
```

---

## Struktur Folder

```
Regression-Testing/
├── conftest.py                   # setup WebDriver, dipanggil otomatis sama pytest
├── pytest.ini                    # konfigurasi pytest
├── requirements.txt
├── README.md
│
├── pages/                        # Page Object Model — satu file per halaman
│   ├── base_page.py              # base class, semua method umum ada di sini
│   ├── home_page.py
│   ├── login_page.py
│   ├── register_page.py
│   ├── product_page.py
│   ├── cart_page.py
│   └── contact_page.py
│
├── tests/
│   ├── test_positive_scenarios.py   # 20 skenario positif
│   └── test_negative_scenarios.py   # 20 skenario negatif
│
├── utils/
│   └── test_data.py              # konstanta & helper function buat test data
│
└── reports/                      # hasil test HTML disimpen di sini
    └── .gitkeep
```

---

## Tech Stack

| Tool | Versi | Kegunaan |
|------|-------|---------|
| Python | 3.13 | Bahasa utama |
| Selenium | 4.18.1 | Kontrol browser |
| pytest | 8.1.1 | Framework testing |
| pytest-html | 4.1.1 | Bikin laporan HTML |
| Selenium Manager | built-in | Download ChromeDriver otomatis |
| Brave Browser | 1.90 / Chromium 148 | Browser yang dipake |

---

## Catatan Penting

- Website automationexercise.com lumayan banyak iklannya jadi load-nya agak lambat — udah diatasi dengan `page_load_strategy = eager` di conftest.py
- Gambar sengaja dinonaktifkan (`imagesEnabled=false`) buat ngirit bandwidth dan mempercepat test
- Setiap test bikin akun baru secara dinamis (email random) jadi gak bentrok satu sama lain
- Kalau mau liat browser-nya buka pas test jalan, sudah bisa langsung — tinggal jalanin aja
- Kalau test tiba-tiba gagal karena timeout, coba jalanin ulang — bisa jadi server automationexercise-nya lagi lambat
