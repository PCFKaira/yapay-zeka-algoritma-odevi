# Sonuç ve Özgün Değerlendirme

Bu çalışmada, üretken yapay zekâ araçları (**Google Gemini** ve **Claude**) sıfırdan algoritma ve temel Python öğrenme sürecinde birer eğitim asistanı olarak kullanılmıştır. Prompt mühendisliği teknikleri uygulanarak ilk (zayıf) ve iyileştirilmiş (ayrıntılı) promptların çıktıları ile iki farklı yapay zekâ aracının aynı prompta verdiği yanıtlar karşılaştırılmıştır.

---

## 1. Çalışma Sürecinde Karşılaşılan Sorunlar
* **İlk promptların yüzeysel kalması:** Kısa ve bağlamsız yazılan promptlarda (*"Algoritma nedir anlat."*, *"Python sayı tahmin oyunu yap."*) yapay zekâ araçları ya çok soyut/akademik tanımlar verdi ya da hata kontrolü olmayan, kırılgan kodlar üretti.
* **Seviye uyuşmazlığı:** Aynı A2-B1 İngilizce kelime tablosu promptunda araçlar farklı zorluk seviyeleri seçti. Claude tam istenen A2-B1 teknik kelimelerini üretirken, Gemini daha temel (A1-A2) kelimelere yöneldi.
* **Kodu doğrudan alıp anlama riski:** Hata ayıklama aşamasında sadece *"bu kodu düzelt"* dendiğinde araçlar hatanın sebebini anlatmadan çözümü verdi. Bu durum, öğrenme yerine kopyala-yapıştır alışkanlığı yaratma riski doğurdu.

---

## 2. Yapay Zekânın Avantajları
* **Kişiselleştirilmiş anlatım:** Rol, hedef kitle (*"kodlama geçmişi olmayan 1. sınıf öğrencisi"*) ve somut örnek (*çay demleme*) eklendiğinde karmaşık kavramlar çok hızlı ve sade şekilde öğrenilebildi.
* **Zaman tasarrufu ve format esnekliği:** Tablo, sözde kod (pseudocode), satır satır yorumlu Python kodu ve örnek cümleler saniyeler içinde düzenli biçimde oluşturuldu.
* **Hata ayıklama desteği:** Kodda yapılan `SyntaxError` veya `IndentationError` gibi temel hataların sebebi ve nasıl önleneceği adım adım öğrenilebildi.
* **Farklı araçlarla çapraz kontrol:** Tek bir araca bağlı kalmayıp hem Gemini hem Claude kullanmak, eksik veya istenen seviyede olmayan çıktıları fark edip en uygun sonucu seçmeyi sağladı.

---

## 3. Yapay Zekânın Sınırlılıkları
* **Prompta aşırı bağımlılık:** Ne kadar net ve kısıtlı prompt yazılırsa o kadar iyi sonuç alınmaktadır; belirsiz isteklerde araç varsayım yaparak genel geçer cevaplar üretir.
* **Doğruluk ve test gereksinimi:** Üretilen kodların gerçekten çalışıp çalışmadığı, uç durumlarda (örneğin sayı yerine harf girildiğinde) çöküp çökmediği mutlaka insan tarafından test edilmelidir.
* **Seviye ve tutarlılık farkları:** Aynı talimat farklı modellerde farklı derinlikte (örneğin A1 vs. A2-B1) sonuçlar verebilmektedir.

---

## 4. Genel Çıkarım
Bu ödev bana yapay zekânın **"ödevi yaptıran bir araç"** değil, doğru soru sorulduğunda (iyi prompt yazıldığında) **"öğreten bir rehber"** olduğunu gösterdi. Doğru rol tanımı, bağlam, kısıt ve çıktı formatı kullanıldığında yapay zekâdan alınan verimin katlanarak arttığını; ancak üretilen her bilginin ve kodun eleştirel gözle kontrol edilmesi gerektiğini deneyimlemiş oldum.
