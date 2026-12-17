# Yapay Zekâ Çıktı Karşılaştırmaları

Bu dosyada iki farklı karşılaştırma yapılmıştır:
1. **İlk Prompt vs. İyileştirilmiş Prompt** karşılaştırması (tek araçta prompt kalitesinin etkisi).
2. **Gemini vs. ChatGPT** karşılaştırması (aynı promptun iki farklı yapay zekâ aracındaki sonuçları).

---

## 1. İlk Prompt ile İyileştirilmiş Prompt Karşılaştırması

### Kullanılan Promptlar
* **İlk Prompt (Kısa/Genel):** `Algoritma nedir anlat.`
* **İyileştirilmiş Prompt (Ayrıntılı):** `Kodlama geçmişi olmayan, üniversite 1. sınıf öğrencisine hitaben "algoritma" kavramını anlat. Günlük hayattan (örneğin çay demleme) 1 somut örnek ver. Ardından Python'da iki sayıyı toplayan basit bir algoritmanın önce sözde kodunu (pseudocode), sonra da her satırı açıklamalı Python kodunu yaz.`

### Ekran Görüntüleri
* İlk Prompt: `ekran-goruntuleri/ilk-prompt-algoritma.jpeg`
* İyileştirilmiş Prompt: `ekran-goruntuleri/iyilestirilmis-prompt-algoritma.jpeg`

### Karşılaştırma Tablosu

| Değerlendirme Kriteri | İlk Prompt Çıktısı | İyileştirilmiş Prompt Çıktısı |
| :--- | :--- | :--- |
| **Dil ve Hedef Kitle Uyumu** | Akademik ve genel bir dil kullandı (*zaman karmaşıklığı*, *alan karmaşıklığı* gibi kavramlara girdi). | Kodlama geçmişi olmayan 1. sınıf öğrencisine uygun, sade ve anlaşılır bir dil kullandı. |
| **Günlük Hayat Örneği** | Çay demlemeyi tek paragrafta özet geçip bıraktı. | Çay demlemeyi **8 net, sıralı adıma** bölerek algoritma mantığını somutlaştırdı. |
| **Uygulama ve Sözde Kod** | İki sayıdan büyüğünü bulma örneğini verdi ancak Python kodu eklemedi. | Önce **BAŞLA / BİTİR** bloklu sözde kodu (pseudocode) gösterdi, ardından Python koduna geçiş yaptı. |
| **Öğreticilik Düzeyi** | Bilgi verir ancak yeni başlayan birinin kafasında kod mantığını tam oturtmaz. | "Adımları karıştırırsanız sonuç değişir" gibi vurgularla sıralama ve netlik mantığını kavratır. |

---

## 2. İki Farklı Yapay Zekâ Aracı Karşılaştırması (Gemini vs. ChatGPT)

Aynı prompt hem **Google Gemini** hem de **ChatGPT** üzerinde denenerek çıktılar kelime seçimi, seviye uygunluğu, telaffuz gösterimi ve örnek cümle kalitesi açısından karşılaştırılmıştır.

### Kullanılan Ortak Prompt
> `Sen deneyimli bir İngilizce öğretmenisin. Bilgisayar ve oyun dünyasına ilgi duyan, sıfırdan Python öğrenen bir üniversite öğrencisi için A2-B1 seviyesinde 15 adet İngilizce kelime seç. Kelimelerin her biri oyun arayüzlerinde, hata mesajlarında veya temel Python dokümantasyonlarında sıkça geçen kelimelerden olsun. Çıktıyı şu sütunlara sahip bir Markdown tablosu olarak ver: Kelime | Türkçe Anlamı | Telaffuz (Okunuş) | Yazılım veya Oyun İçinde Örnek Cümle | Türkçe Çevirisi.`

### Ekran Görüntüleri
* Gemini Çıktısı: `ekran-goruntuleri/gemini-ingilizce-tablo.jpeg`
* ChatGPT Çıktısı: `ekran-goruntuleri/chatgpt-ingilizce-tablo.jpeg`

### Karşılaştırma Tablosu

| Kriter | Gemini Çıktısı | ChatGPT Çıktısı |
| :--- | :--- | :--- |
| **Seçilen Kelimeler (İlk 12)** | *Execute, Default, Invalid, Require, Debug, Render, Toggle, Launch, Crash, Variable, Condition, Value* | *Run, Save, Load, Error, File, Create, Delete, Update, Input, Output, Player, Level* |
| **Seviye Uygunluğu (A2-B1)** | Tam olarak **A2-B1** seviyesinde; gerçek hata mesajlarında ve oyun ayar
