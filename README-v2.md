# 🚗 Araç Kiralama Otomasyon Sistemi

PySide6 (Qt for Python) frameworkü kullanılarak geliştirilmiş, modern ve kullanıcı dostu arayüze sahip bir masaüstü araç kiralama yönetim otomasyonudur. Bu proje; müşteri ilişkileri, araç filosu yönetimi ve kiralama süreçlerini tek bir merkezden organize etmek amacıyla modüler bir mimariyle tasarlanmıştır.

Sistem, ilk çalıştırılma esnasında gerekli tüm veritabanı tablolarını kod tabanlı olarak otomatik şekilde kurgular; böylece harici bir `.sql` dosyası yükleme zahmetini ortadan kaldırır.

---

## ✨ Öne Çıkan Özellikler

- **Müşteri Yönetimi Modülü:** Yeni müşteri kaydı, mevcut bilgilerin güncellenmesi, müşteri silme ve detaylı arama/listeleme fonksiyonları.
- **Araç Filo Yönetimi Modülü:** Filoda bulunan araçların marka, model, plaka, sınıf ve kiralama durumu (müsait/kirada) gibi teknik detaylarının anlık takibi.
- **Kiralama İşlemleri Başlatma & Takip:** Seçilen müşteriye, müsait durumdaki bir aracın kiralama süresi, günlük ücret ve toplam maliyet hesaplamalarıyla atanması.
- **Dinamik Listeleme ve Filtreleme:** Kayıtlar arasında hızlı arama yapmayı sağlayan, veri yoğunluğunu minimize eden optimize edilmiş tablo görünümleri.
- **Otomatik Veritabanı Yapılandırması (Code-First):** Veritabanı bağlantısı kurulduğunda, tablolar ve ilişkiler sistem tarafından otomatik olarak MySQL üzerinde oluşturulur.

---

## 🛠️ Kullanılan Teknolojiler

- **Dil:** Python 3.x
- **Arayüz Frameworkü:** PySide6 (Qt6 for Python)
- **Arayüz Tasarımı:** Qt Designer (`.ui` biçimi)
- **Veritabanı:** MySQL
- **Geliştirme Yapısı:** PyProject (TOML tabanlı modern proje konfigürasyonu)

---

## 📂 Klasör Yapısı

Projenin GitHub üzerinde profesyonel ve kurumsal standartlara uygun görünmesi için dosyalar aşağıdaki hiyerarşik düzende konumlandırılmalıdır:

```text
Arac_Kiralama_Sistemi/
│
├── src/                        # Uygulamanın çalıştırılabilir kaynak kodları
│   ├── widget.py               # Sistemin kalbi; ana mantık, buton tetiklemeleri ve DB bağlantıları
│   ├── ui_arac.py              # arac.ui dosyasından dönüştürülen Python arayüz kodu
│   ├── ui_form.py              # form.ui dosyasından dönüştürülen Python arayüz kodu
│   ├── ui_kiralama.py          # kiralama.ui dosyasından dönüştürülen Python arayüz kodu
│   ├── ui_liste.py             # liste.ui dosyasından dönüştürülen Python arayüz kodu
│   └── ui_musteri.py           # musteri.ui dosyasından dönüştürülen Python arayüz kodu
│
├── ui_design/                  # Qt Designer ile hazırlanan ham arayüz şablonları
│   ├── arac.ui                 # Araç yönetim ekranı tasarımı
│   ├── form.ui                 # Ana yönetim paneli tasarımı
│   ├── kiralama.ui             # Kiralama sözleşme ve işlem ekranı tasarımı
│   ├── liste.ui                # Genel raporlama ve listeleme ekranı tasarımı
│   └── musteri.ui              # Müşteri yönetim ekranı tasarımı
│
├── .gitignore                  # Git havuzuna dahil edilmeyecek gereksiz dosyalar listesi
├── pyproject.toml              # Proje bağımlılık ve araç konfigürasyon ayarları
├── requirements.txt            # Gerekli Python kütüphanelerinin listesi (PySide6 vb.)
└── README.md                   # Proje tanıtım ve kullanım kılavuzu (Şu an okuduğunuz dosya)
```

---

## 🚀 Kurulum ve Çalıştırma

Projeyi yerel bilgisayarınızda ayağa kaldırmak için aşağıdaki adımları sırasıyla takip edebilirsiniz:

### 1. Ön Gereksinimler
Bilgisayarınızda **Python 3.x** ve aktif bir **MySQL Server** kurulumunun olduğundan emin olun.

### 2. Depoyu Klonlayın
Öncelikle projeyi GitHub üzerinden yerel makinenize indirin:
```bash
git clone https://github.com/kullanici_adi/Arac_Kiralama_Sistemi.git
cd Arac_Kiralama_Sistemi
```

### 3. Bağımlılıkları Yükleyin
Gerekli olan `PySide6` ve diğer alt bileşenleri yüklemek için terminalde şu komutu çalıştırın:
```bash
pip install -r requirements.txt
```

### 4. Veritabanı Bağlantısı ve Çalıştırma
`src/widget.py` dosyasını açarak MySQL kullanıcı adı (`user`) ve şifre (`password`) bilgilerinizi kendi yerel sunucu ayarlarınıza göre güncelleyin. Ardından uygulamayı başlatın:
```bash
python src/widget.py
```
*Uygulama ilk açıldığında veritabanını ve tabloları otomatik olarak kurgulayacaktır.*

---

## 🛠️ Geliştiriciler İçin: Tasarımları Güncelleme

Eğer arayüz tasarımlarında (`.ui` dosyalarında) bir değişiklik yapmak isterseniz, Qt Designer programı ile `ui_design/` klasöründeki ilgili dosyayı düzenledikten sonra Python koduna dönüştürmek için şu komut şablonunu kullanabilirsiniz:

```bash
pyside6-uic ui_design/form.ui -o src/ui_form.py
```

---

## 📝 Lisans

Bu proje **MIT Lisansı** altında lisanslanmıştır. Detaylı bilgi için proje dizinindeki lisans metnine göz atabilirsiniz.
