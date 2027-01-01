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
| <img width="411" height="390" alt="Giriş Ekranı" src="https://github.com/user-attachments/assets/9c640b0a-33e6-40e2-970f-4109415a99ff" /> | <img width="409" height="393" alt="Giriş Yap" src="https://github.com/user-attachments/assets/f9640ad4-c8a7-4664-a23b-d0f6599048b0" />| <img width="390" height="460" alt="Kayıt Ekranı" src="https://github.com/user-attachments/assets/116747f6-13e4-4b82-b767-9d1b99637308" />| <img width="388" height="464" alt="Kayıt İşlemi Tamamlandı" src="https://github.com/user-attachments/assets/4433b37b-5ad1-40e5-a993-dd9475d83b2d" />|

### Ana Menü ve İşlemler

| Kitaplar Listesi | Kitap Seçme ve Onay | Ödünç Alınan Kitap (Boş) | Ödünç Alınan Kitap (Aktif) |
| :---: | :---: | :---: | :---: |
| <img width="1106" height="740" alt="Ana Menü Kitaplar Listesi" src="https://github.com/user-attachments/assets/8fefdb44-9eb1-49d9-9360-0bcfc8d1b929" />| <img width="1109" height="743" alt="Ana Menü Kitap Seçme" src="https://github.com/user-attachments/assets/74bee707-0c61-4dd0-b009-2d198d785f28" />| <img width="1110" height="737" alt="Ana Menü Ödünç Alınan Kitaplar 1" src="https://github.com/user-attachments/assets/196a2b77-f640-42ed-9c5c-f6a76b2b004d" />| <img width="1107" height="737" alt="Ana Menü Ödünç Alınan Kitaplar 2" src="https://github.com/user-attachments/assets/3d18930a-7ffe-4294-9152-7d31d0b87657" />|

| Geçmişim (Boş) | Geçmişim (Kayıtlı) | Kitap İade Etme | Kitap İade Edilince |
| :---: | :---: | :---: | :---: |
| <img width="1108" height="740" alt="Ana Menü Kitap Alma Geçmişim" src="https://github.com/user-attachments/assets/88bedde3-dc78-4fce-8526-f8eb6a996f33" />| <img width="1107" height="738" alt="Ana Menü Kitap Alma Geçmişim 2" src="https://github.com/user-attachments/assets/1df40156-10a4-4757-b703-85c92f471039" />| <img width="1112" height="738" alt="Kitap İade Etme" src="https://github.com/user-attachments/assets/a852eadf-9200-4e23-af1f-16818447bafe" />| <img width="1111" height="742" alt="Kitap İade Edildi" src="https://github.com/user-attachments/assets/9506545b-87be-4958-9c05-bb8354d69762" />|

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
