import sys
import mysql.connector
from PySide6.QtWidgets import QApplication, QWidget, QMessageBox, QTableWidgetItem, QHeaderView
from PySide6.QtCore import QDate

from ui_form import Ui_Widget
from ui_musteri import Ui_Form as Ui_Musteri
from ui_arac import Ui_Form as Ui_Arac
from ui_kiralama import Ui_Form as Ui_Kiralama
from ui_liste import Ui_Form as Ui_Liste


class Database:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="deneme",
            database="db90240000213",
            autocommit=True
        )
        self.tablolari_olustur()
        self.ilk_verileri_ekle()

    def cursor(self):
        return self.conn.cursor(dictionary=True)

    def tablolari_olustur(self):
        with self.cursor() as c:
            c.execute("""
            CREATE TABLE IF NOT EXISTS musteriler (
                id INT AUTO_INCREMENT PRIMARY KEY,
                ad VARCHAR(50),
                soyad VARCHAR(50),
                tc VARCHAR(11),
                dogum_tarihi DATE,
                adres TEXT,
                telefon VARCHAR(20),
                meslek VARCHAR(50),
                ehliyet_sinifi VARCHAR(10),
                medeni_durum VARCHAR(20),
                egitim_durumu VARCHAR(30)
            )
            """)

            c.execute("""
            CREATE TABLE IF NOT EXISTS araclar (
                id INT AUTO_INCREMENT PRIMARY KEY,
                tur VARCHAR(50),
                marka VARCHAR(50),
                model VARCHAR(50),
                uretim_yili INT,
                yakit VARCHAR(30),
                vites VARCHAR(30),
                motor_gucu VARCHAR(30),
                kasa_tipi VARCHAR(30),
                motor_hacmi VARCHAR(30),
                cekis VARCHAR(30),
                kapi INT,
                renk VARCHAR(30),
                motor_no VARCHAR(50),
                sasi_no VARCHAR(50),
                gunluk_ucret FLOAT,
                kirada BOOLEAN,
                kullanim_disi BOOLEAN,
                menzil INT NULL
            )
            """)

            c.execute("""
            CREATE TABLE IF NOT EXISTS kiralamalar (
                id INT AUTO_INCREMENT PRIMARY KEY,
                musteri_id INT,
                arac_id INT,
                baslangic_tarihi DATE,
                gun_sayisi INT,
                toplam_tutar FLOAT,
                FOREIGN KEY (musteri_id) REFERENCES musteriler(id),
                FOREIGN KEY (arac_id) REFERENCES araclar(id)
            )
            """)

    def ilk_verileri_ekle(self):
        with self.cursor() as c:
            c.execute("SELECT COUNT(*) AS sayi FROM musteriler")
            musteri_sayi = c.fetchone()["sayi"]

            c.execute("SELECT COUNT(*) AS sayi FROM araclar")
            arac_sayi = c.fetchone()["sayi"]

            if musteri_sayi == 0:
                c.execute("""
                    INSERT INTO musteriler
                    (ad, soyad, tc, dogum_tarihi, adres, telefon, meslek, ehliyet_sinifi, medeni_durum, egitim_durumu)
                    VALUES
                    ('Ferhat','Yılmaz','11111111111','1998-05-10','İstanbul','05550000001','Mühendis','B','Bekar','Üniversite'),
                    ('Emirhan','Demir','22222222222','1995-03-20','Ankara','05550000002','Teknisyen','B','Evli','Lise'),
                    ('Ahmet','Kaya','33333333333','2000-11-01','İzmir','05550000003','Öğrenci','B','Bekar','Üniversite')
                """)

            if arac_sayi == 0:
                c.execute("""
                    INSERT INTO araclar
                    (tur, marka, model, uretim_yili, yakit, vites, motor_gucu, kasa_tipi, motor_hacmi, cekis,
                     kapi, renk, motor_no, sasi_no, gunluk_ucret, kirada, kullanim_disi, menzil)
                    VALUES
                    ('Binek','Toyota','Corolla',2020,'Benzin','Otomatik','132 HP','Sedan','1.6','Önden',4,'Beyaz','MN001','SN001',900,0,0,NULL),
                    ('Binek','Renault','Clio',2019,'Dizel','Manuel','90 HP','Hatchback','1.5','Önden',4,'Gri','MN002','SN002',750,0,0,NULL),
                    ('SUV','Tesla','Model Y',2022,'Elektrik','Otomatik','300 HP','SUV','Elektrik','4x4',4,'Beyaz','MN004','SN004',1200,0,0,480)
                """)


class AnaMenu(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Widget()
        self.ui.setupUi(self)

        self.ui.btn_musteri.clicked.connect(self.musteri_ac)
        self.ui.btn_arac.clicked.connect(self.arac_ac)
        self.ui.btn_kiralama.clicked.connect(self.kiralama_ac)
        self.ui.btn_liste.clicked.connect(self.liste_ac)

    def musteri_ac(self):
        self.pencere = MusteriPencere()
        self.pencere.show()
        self.close()

    def arac_ac(self):
        self.pencere = AracPencere()
        self.pencere.show()
        self.close()

    def kiralama_ac(self):
        self.pencere = KiralamaPencere()
        self.pencere.show()
        self.close()

    def liste_ac(self):
        self.pencere = ListePencere()
        self.pencere.show()
        self.close()


class MusteriPencere(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Musteri()
        self.ui.setupUi(self)
        self.db = Database()

        self.ui.btn_geri.clicked.connect(self.geri)
        self.ui.btn_kaydet.clicked.connect(self.kaydet)

    def geri(self):
        self.ana = AnaMenu()
        self.ana.show()
        self.close()

    def kaydet(self):
        try:
            with self.db.cursor() as c:
                c.execute("""
                    INSERT INTO musteriler
                    (ad, soyad, tc, dogum_tarihi, adres, telefon, meslek,
                     ehliyet_sinifi, medeni_durum, egitim_durumu)
                    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
                """, (
                    self.ui.line_ad.text(),
                    self.ui.line_soyad.text(),
                    self.ui.line_tc.text(),
                    self.ui.date_dogum.date().toString("yyyy-MM-dd"),
                    self.ui.text_adres.toPlainText(),
                    self.ui.line_tel.text(),
                    self.ui.line_meslek.text(),
                    self.ui.combo_ehliyet.currentText(),
                    self.ui.combo_medeni.currentText(),
                    self.ui.combo_egitim.currentText()
                ))
            QMessageBox.information(self, "Başarılı", "Müşteri kaydedildi")
        except Exception as e:
            QMessageBox.critical(self, "Hata", str(e))


class AracPencere(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Arac()
        self.ui.setupUi(self)
        self.db = Database()

        self.ui.btn_geri.clicked.connect(self.geri)
        self.ui.btn_kaydet.clicked.connect(self.kaydet)

        self.ui.label_menzil.hide()
        self.ui.line_menzil.hide()
        self.ui.combo_yakit.currentTextChanged.connect(self.yakit_degisti)

    def geri(self):
        self.ana = AnaMenu()
        self.ana.show()
        self.close()

    def yakit_degisti(self, text):
        if text.lower() == "elektrik":
            self.ui.label_menzil.show()
            self.ui.line_menzil.show()
        else:
            self.ui.label_menzil.hide()
            self.ui.line_menzil.hide()
            self.ui.line_menzil.clear()

    def kaydet(self):
        try:
            with self.db.cursor() as c:
                c.execute("""
                    INSERT INTO araclar
                    (tur, marka, model, uretim_yili, yakit, vites,
                     motor_gucu, kasa_tipi, motor_hacmi, cekis,
                     kapi, renk, motor_no, sasi_no, gunluk_ucret,
                     kirada, kullanim_disi, menzil)
                    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
                """, (
                    self.ui.combo_tur.currentText(),
                    self.ui.line_marka.text(),
                    self.ui.line_model.text(),
                    self.ui.spin_yil.value(),
                    self.ui.combo_yakit.currentText(),
                    self.ui.combo_vites.currentText(),
                    self.ui.line_motor_gucu.text(),
                    self.ui.line_kasa.text(),
                    self.ui.line_motor_hacmi.text(),
                    self.ui.combo_cekis.currentText(),
                    self.ui.spin_kapi.value(),
                    self.ui.line_renk.text(),
                    self.ui.line_motor_no.text(),
                    self.ui.line_sasi_no.text(),
                    self.ui.spin_ucret.value(),
                    self.ui.check_kirada.isChecked(),
                    self.ui.check_kullanim.isChecked(),
                    self.ui.line_menzil.text() if self.ui.combo_yakit.currentText().lower() == "elektrik" else None
                ))
            QMessageBox.information(self, "Başarılı", "Araç kaydedildi")
        except Exception as e:
            QMessageBox.critical(self, "Hata", str(e))


class KiralamaPencere(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Kiralama()
        self.ui.setupUi(self)
        self.db = Database()

        self.ui.date_baslangic.setDate(QDate.currentDate())
        self.ui.btn_geri.clicked.connect(self.geri)
        self.ui.btn_kirala.clicked.connect(self.kirala)

        self.ui.spin_gun.valueChanged.connect(self.hesapla)
        self.ui.combo_arac.currentIndexChanged.connect(self.hesapla)

        self.yukle()

    def geri(self):
        self.ana = AnaMenu()
        self.ana.show()
        self.close()

    def yukle(self):
        self.ui.combo_marka.clear()
        self.ui.combo_arac.clear()

        with self.db.cursor() as c:
            c.execute("SELECT id, ad, soyad FROM musteriler")
            for m in c.fetchall():
                self.ui.combo_marka.addItem(f"{m['ad']} {m['soyad']}", m['id'])

            c.execute("SELECT id, marka, model, gunluk_ucret FROM araclar WHERE kirada=0")
            for a in c.fetchall():
                self.ui.combo_arac.addItem(f"{a['marka']} {a['model']}", (a['id'], a['gunluk_ucret']))

        self.hesapla()

    def hesapla(self):
        if not self.ui.combo_arac.currentData():
            self.ui.label_toplam.setText("0 TL")
            return

        arac_id, ucret = self.ui.combo_arac.currentData()
        gun = self.ui.spin_gun.value()
        toplam = gun * float(ucret)

        with self.db.cursor() as c:
            c.execute("SELECT yakit FROM araclar WHERE id=%s", (arac_id,))
            yakit = c.fetchone()["yakit"]

        if yakit.lower() == "elektrik":
            toplam = toplam * 0.5

        self.ui.label_toplam.setText(f"{toplam} TL")

    def kirala(self):
        if not self.ui.combo_arac.currentData():
            QMessageBox.warning(self, "Uyarı", "Kiralanabilir araç yok")
            return

        arac_id, ucret = self.ui.combo_arac.currentData()
        gun = self.ui.spin_gun.value()

        with self.db.cursor() as c:
            c.execute("SELECT yakit FROM araclar WHERE id=%s", (arac_id,))
            yakit = c.fetchone()["yakit"]

        toplam = gun * float(ucret)

        if yakit.lower() == "elektrik":
            toplam = toplam * 0.5

        with self.db.cursor() as c:
            c.execute("""
                INSERT INTO kiralamalar
                (musteri_id, arac_id, baslangic_tarihi, gun_sayisi, toplam_tutar)
                VALUES (%s,%s,%s,%s,%s)
            """, (
                self.ui.combo_marka.currentData(),
                arac_id,
                self.ui.date_baslangic.date().toString("yyyy-MM-dd"),
                gun,
                toplam
            ))
            c.execute("UPDATE araclar SET kirada=1 WHERE id=%s", (arac_id,))

        QMessageBox.information(self, "Başarılı", f"Toplam Tutar: {toplam} TL")
        self.geri()


class ListePencere(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Liste()
        self.ui.setupUi(self)
        self.db = Database()

        self.ui.table_kiralar.setColumnCount(6)
        self.ui.table_kiralar.horizontalHeader().setStretchLastSection(True)
        self.ui.table_kiralar.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

        self.ui.btn_geri.clicked.connect(self.geri)
        self.ui.btn_yenile.clicked.connect(self.yukle)
        self.yukle()

    def geri(self):
        self.ana = AnaMenu()
        self.ana.show()
        self.close()

    def yukle(self):
        with self.db.cursor() as c:
            c.execute("""
                SELECT
                    m.ad, m.soyad,
                    a.marka, a.model,
                    k.baslangic_tarihi,
                    DATE_ADD(k.baslangic_tarihi, INTERVAL k.gun_sayisi DAY) AS bitis_tarihi,
                    k.gun_sayisi,
                    k.toplam_tutar
                FROM kiralamalar k
                JOIN musteriler m ON m.id = k.musteri_id
                JOIN araclar a ON a.id = k.arac_id
            """)
            veriler = c.fetchall()

        self.ui.table_kiralar.setRowCount(0)

        for r, v in enumerate(veriler):
            self.ui.table_kiralar.insertRow(r)
            self.ui.table_kiralar.setItem(r, 0, QTableWidgetItem(f"{v['ad']} {v['soyad']}"))
            self.ui.table_kiralar.setItem(r, 1, QTableWidgetItem(f"{v['marka']} {v['model']}"))
            self.ui.table_kiralar.setItem(r, 2, QTableWidgetItem(str(v['baslangic_tarihi'])))
            self.ui.table_kiralar.setItem(r, 3, QTableWidgetItem(str(v['bitis_tarihi'])))
            self.ui.table_kiralar.setItem(r, 4, QTableWidgetItem(str(v['gun_sayisi'])))
            self.ui.table_kiralar.setItem(r, 5, QTableWidgetItem(str(v['toplam_tutar'])))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    pencere = AnaMenu()
    pencere.show()
    sys.exit(app.exec())
