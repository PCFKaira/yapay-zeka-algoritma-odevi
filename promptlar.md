# İlk ve İyileştirilmiş Promptlar (5 Prompt Çifti)

Bu dosyada, "Algoritma ve Temel Programlama Problemlerini Çözme" konusu kapsamında hazırlanan 5 farklı promptun ilk (kısa/belirsiz) ve iyileştirilmiş (rol, bağlam, kısıt ve format içeren) hâlleri ile üretilen cevapların karşılaştırması yer almaktadır.

---

## Prompt 1: Algoritma Mantığını Kavrama

* **İlk Prompt:**
  > `Algoritma nedir anlat.`
* **İyileştirilmiş Prompt:**
  > `Kodlama geçmişi olmayan, üniversite 1. sınıf öğrencisine hitaben "algoritma" kavramını anlat. Günlük hayattan (örneğin çay demleme) 1 somut örnek ver. Ardından Python'da iki sayıyı toplayan basit bir algoritmanın önce sözde kodunu (pseudocode), sonra da her satırı açıklamalı Python kodunu yaz.`

### Cevap Karşılaştırması
* **İlk Prompt Cevabı:** Sözlük tanımına benzer, genel ve soyut bir açıklama üretir ("Bir problemi çözmek için izlenen sonlu ve sıralı adımlar bütünüdür..."). Örnek verse bile teknik terimler (girdi, çıktı, zaman karmaşıklığı vb.) kullanabilir ve yeni başlayan biri için kafada canlanması zordur.
* **İyileştirilmiş Prompt Cevabı:** Hedef kitle belirtildiği için sade bir dil kullanır. Çay demleme örneğiyle mantığı oturtur, ardından sözde kod (pseudocode) ile Python kodu arasındaki geçişi satır satır yorumlarla gösterir.

---

## Prompt 2: Koşul Yapıları (if - elif - else)

* **İlk Prompt:**
  > `Python if else örneği ver.`
* **İyileştirilmiş Prompt:**
  > `Python'a yeni başlayan biri için if, elif ve else yapılarını anlat. Bir öğrencinin girdiği vize (%40) ve final (%60) notuna göre ortalamasını hesaplayan ve 60 üzerindeyse "Geçti", 50-59 arasındaysa "Şartlı Geçti", 50 altındaysa "Kaldı" yazdıran bir program yaz. Her satırın yanına yorum satırı (#) ile ne işe yaradığını ekle ve kullanıcının yanlışlıkla harf girmesi durumunda programın çökmemesi için try-except ile basit bir hata kontrolü ekle.`

### Cevap Karşılaştırması
* **İlk Prompt Cevabı:** Genellikle `yas >= 18` gibi en temel 4-5 satırlık klasik örneği verir. `elif` kullanımına, gerçek hayat senaryosuna veya kullanıcı hatasına değinmez.
* **İyileştirilmiş Prompt Cevabı:** Öğrenci hayatından doğrudan ilgili bir problem (vize-final hesaplama) çözer, üçlü karar yapısını (`if/elif/else`) öğretir ve `try-except` ekleyerek gerçek dünyada çalışan, çökmeyen bir kod üretir.

---

## Prompt 3: Döngüler (for ve while)

* **İlk Prompt:**
  > `Python döngüleri nedir?`
* **İyileştirilmiş Prompt:**
  > `Python'daki for ve while döngüleri arasındaki farkı bir tablo ile karşılaştır. Hangisinin hangi durumda kullanılacağını 1'er cümleyle açıkla. Ardından while döngüsü kullanarak kullanıcı "q" tuşuna basana kadar sayı girmesini isteyen ve sonunda girilen sayıların toplamını ekrana yazdıran açıklamalı bir Python kodu yaz.`

### Cevap Karşılaştırması
* **İlk Prompt Cevabı:** Uzun paragraflarla her iki döngüyü ayrı ayrı tanımlar; okunması ve akılda kalması zordur. Pratik bir kullanım senaryosu içermez.
* **İyileştirilmiş Prompt Cevabı:** İstenen tablo formatı sayesinde iki döngü arasındaki fark (tekrar sayısı belli / koşula bağlı) tek bakışta anlaşılır. Verilen `while` örneği ise `break` ve döngü kontrolünü somut olarak öğretir.

---

## Prompt 4: Hata Ayıklama (Debugging)

* **İlk Prompt:**
  > `Bu kod çalışmıyor düzelt: for i in range(5) print(i)`
* **İyileştirilmiş Prompt:**
  > `Aşağıdaki Python kodunu incele: "for i in range(5) print(i)". Kodu doğrudan düzeltip geçmek yerine; 1) Hatanın türünü (SyntaxError / IndentationError) ve sebebini yeni başlayan birine anlat, 2) Düzeltilmiş hâlini göster, 3) Bu tür hataları bir daha yapmamak için 2 kısa ipucu ver.`

### Cevap Karşılaştırması
* **İlk Prompt Cevabı:** Genellikle sadece düzeltilmiş kodu (`for i in range(5):\n    print(i)`) ve kısa bir "İki nokta üst üste eksik" cümlesini verir. Öğrenci hatanın nedenini ve Python'daki girinti (indentation) mantığını kavramadan kopyala-yapıştır yapar.
* **İyileştirilmiş Prompt Cevabı:** Hata türünü öğretir, eksik olan `:` ve girinti kuralını açıklar ve tekrarlanmaması için pratik ipuçları sunar. Yapay zekâyı "kodu yazan" değil "öğreten" bir araca dönüştürür.

---

## Prompt 5: Nihai Ürün Tasarımı (Mini Uygulama)

* **İlk Prompt:**
  > `Python sayı tahmin oyunu yap.`
* **İyileştirilmiş Prompt:**
  > `Python'a yeni başlayan bir öğrencinin ödev olarak sunabileceği, 1 ile 100 arasında rastgele sayı tutan bir "Sayı Tahmin Oyunu" yaz. Şu özellikler mutlaka olsun: 1) Kullanıcının 7 tahmin hakkı olsun, 2) Her yanlış tahminde "Daha büyük" veya "Daha küçük" ipucu versin, 3) Harf girilirse veya 1-100 dışı sayı girilirse hak düşmeden uyarı versin, 4) Kod temiz fonksiyonlara bölünmüş ve Türkçe yorum satırlarıyla açıklanmış olsun. Çıktıda sadece kodu değil, programın çalışma adımlarını (algoritmasını) da madde madde yaz.`

### Cevap Karşılaştırması
* **İlk Prompt Cevabı:** En temel `while` döngülü, hak sınırı ve hata kontrolü olmayan, kırılgan bir kod üretir (kullanıcı harf yazdığında `ValueError` verip çöker).
* **İyileştirilmiş Prompt Cevabı:** Hak sınırı, yönlendirme ipuçları, girdi doğrulama ve algoritma özetini içeren; doğrudan GitHub `ciktilar/` klasörüne konulup teslim edilebilecek, profesyonel ve açıklamalı bir nihai ürün üretir.
