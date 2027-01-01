# VektorelBilisimProje3
# Kütüphane Yönetim Sistemi

Kullanıcıların üye olabildiği, giriş yapabildiği, kitap kataloğunda arama yapabildiği, kitap ödünç alıp iade edebildiği ve ödünç alma geçmişini görüntüleyebildiği masaüstü kütüphane otomasyonu uygulaması.

## Özellikler

- **Üyelik ve Giriş Sistemi:** Ad Soyad, Kullanıcı Adı, Şifre ve Şifre Tekrar alanlarıyla kayıt olma; kullanıcı adı ve şifre ile giriş yapma.
- **Rol Göstergesi:** Ana ekranda aktif kullanıcı bilgisi ve rol gösterimi (`Standart Kullanıcı`).
- **Kitap Kataloğu ve Arama:** ID, Kitap Adı, Yazar, ISBN, Kategori ve Stok (`mevcut/toplam`) sütunlarıyla kitap listeleme; kitap, yazar veya ISBN üzerinden arama.
- **Kitap Ödünç Alma:** Kataloğdan kitap seçip onay penceresi üzerinden ödünç alma ve stok sayısını güncelleme.
- **Aktif Ödünç Takibi ve İade:** Şu anda ödünç alınan kitabın detaylarını (kitap, yazar, alınma zamanı) görüntüleme ve **Kitabı İade Et** butonuyla iade etme.
- **Geçmişim Sekmesi:** Ödünç alınan kitapların kitap, yazar, alınma tarihi ve durum (`Ödünçte` vb.) bilgileriyle listelenmesi.

## Ekran Görüntüleri

> Not: Aşağıdaki dosya yollarını repodaki görsel klasörüne göre düzenleyin (ör. `screenshots/Giriş Ekranı.png`).

### Kimlik Doğrulama

| Giriş Ekranı | Giriş Yap | Kayıt Ekranı | Kayıt İşlemi Tamamlandı |
| :---: | :---: | :---: | :---: |
| ![Giriş Ekranı](<img width="411" height="390" alt="Giriş Ekranı" src="https://github.com/user-attachments/assets/9c640b0a-33e6-40e2-970f-4109415a99ff" />
) | ![Giriş Yap](Giriş%20Yap.png) | ![Kayıt Ekranı](Kayıt%20Ekranı.png) | ![Kayıt İşlemi Tamamlandı](Kayıt%20İşlemi%20Tamamlandı.png) |

### Ana Menü ve İşlemler

| Kitaplar Listesi | Kitap Seçme ve Onay | Ödünç Alınan Kitap (Boş) | Ödünç Alınan Kitap (Aktif) |
| :---: | :---: | :---: | :---: |
| ![Ana Menü Kitaplar Listesi](Ana%20Menü%20Kitaplar%20Listesi.png) | ![Ana Menü Kitap Seçme](Ana%20Menü%20Kitap%20Seçme.png) | ![Ana Menü Ödünç Alınan Kitaplar 1](Ana%20Menü%20Ödünç%20Alınan%20Kitaplar%201.png) | ![Ana Menü Ödünç Alınan Kitaplar 2](Ana%20Menü%20Ödünç%20Alınan%20Kitaplar%202.png) |

| Geçmişim (Boş) | Geçmişim (Kayıtlı) |
| :---: | :---: |
| ![Ana Menü Kitap Alma Geçmişim](Ana%20Menü%20Kitap%20Alma%20Geçmişim.png) | ![Ana Menü Kitap Alma Geçmişim 2](Ana%20Menü%20Kitap%20Alma%20Geçmişim%202.png) |

## Kullanım Akışı

1. **Kayıt Ol:** Giriş ekranındaki **Üye Ol** butonuna tıkla, bilgilerini gir ve **Kayıt Ol** ile üyeliğini oluştur.
2. **Giriş Yap:** Kullanıcı adı ve şifrenle **Giriş Yap** butonuna bas.
3. **Kitap Ara ve Ödünç Al:** **Kitaplar** sekmesinde arama yap veya listeden bir kitap seçip **Kitap Ödünç Al** butonuna tıkla; onay penceresinde **Yes** seçeneğini seç.
4. **İade Et:** **Ödünç Aldığım Kitap** sekmesine geçerek aktif ödünç kaydını gör ve **Kitabı İade Et** ile işlemi tamamla.
5. **Geçmişi İncele:** **Geçmişim** sekmesinden ödünç alma kayıtlarını kontrol et.

## Kurulum ve Çalıştırma

Bu bölüm projenin kullandığı teknoloji yığınına (ör. Python/Tkinter, C#/WinForms, veritabanı motoru) göre güncellenmelidir:

```bash
git clone <REPO_URL>
cd <PROJE_KLASORU>
