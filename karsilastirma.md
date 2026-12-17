# Çıktı Karşılaştırmaları ve Doğruluk Kontrolü

## 1. İlk Prompt vs. İyileştirilmiş Prompt Karşılaştırması
Örnek olarak **Prompt 1** üzerinden yapılan karşılaştırma aşağıdadır:

| Kriter | İlk Prompt (`"İngilizce kelimeler öğret."`) | İyileştirilmiş Prompt |
| :--- | :--- | :--- |
| **Odak / Bağlam** | Çok genel ve rastgele (elma, masa, okul vb. temel kelimeler). | Doğrudan yazılım, oyun arayüzü ve temel Python terimlerine odaklı. |
| **Seviye Uygunluğu** | Seviye belirtilmediği için rastgele zorlukta. | A2-B1 seviyesinde, öğrencinin ihtiyacına tam uygun. |
| **Format ve Okunabilirlik** | Düz liste hâlinde, bağlamdan kopuk. | Tablo formatında, telaffuz ve örnek cümlelerle düzenli. |
| **Kullanışlılık** | Öğrenme motivasyonu düşük, doğrudan kullanılamaz. | Anında çalışılabilir ve not alınabilir somut bir materyal. |

---

## 2. Araç Karşılaştırması (ChatGPT vs. Gemini)
Aynı iyileştirilmiş prompt (**Prompt 1**) her iki araçta da test edilerek elde edilen gerçek çıktılara göre karşılaştırılmıştır:

| Karşılaştırma Kriteri | ChatGPT | Gemini |
| :--- | :--- | :--- |
| **Kelime Seçimi ve Seviye (A2-B1)** | *Run, Save, Load, Error, File, Create, Delete, Update, Input, Output, Player, Level* gibi daha temel (A1-A2) ve günlük kelimeleri seçti. | *Execute, Default, Invalid, Require, Debug, Render, Toggle, Launch, Crash, Variable, Condition, Value* gibi doğrudan A2-B1 seviyesine uyan ve teknik derinliği olan kelimeleri seçti. |
| **Telaffuz (Okunuş) Gösterimi** | Okunuşları sade ve düz metin olarak verdi (*Ran, Seyv, Loud, Erır, Kriyeyt*). | Vurgulanması gereken heceyi büyük harfle ve tireyle ayırarak (*EK-si-kyut, di-FOLT, in-VA-lid, KREŞ*) daha öğretici bir telaffuz gösterimi sundu. |
| **Örnek Cümlelerin Doğallığı** | Kısa, basit ve anlaşılır cümleler kurdu (*"Run the Python program."*, *"Loading the game..."*). | Gerçek hayatta karşılaşılan hata mesajlarını ve oyun senaryolarını doğrudan kullandı (*"SyntaxError: invalid syntax in line 4."*, *"The game crashed right before the final boss."*). |
| **Türkçe Anlam ve Çeviri** | Her kelimeye tek ve net bir Türkçe karşılık verdi; çeviriler sade ve doğruydu. | Bazı kelimelerde birden fazla bağlamsal anlam (*"Çalıştırmak, yürütmek"*, *"Çökmek, aniden kapanmak"*) vererek zenginlik kattı. |
| **İstenen Formata Uyum** | 5 sütunlu Markdown tablosunu eksiksiz oluşturdu ve kelimeleri 1'den başlayarak numaralandırdı. | İstenen 5 sütunlu Markdown tablosunu numarasız ve temiz bir şekilde oluşturdu. |

---

## 3. Doğruluk Kontrolü (Fact-Checking)
Her iki yapay zekâ aracının ürettiği kelimelerin anlamları, telaffuzları ve Python/oyun bağlamları kontrol edilmiştir:
* **İngilizce Kelime ve Anlamları:** Cambridge Dictionary ve Tureng üzerinden çift kontrol yapıldı. Her iki aracın verdiği kelime anlamları ve cümle çevirileri doğrudur.
* **Telaffuz Kontrolü:** ChatGPT'de *Load* kelimesinin okunuşu *"Loud"* olarak yazılmıştır; ancak Türkçede *"Loud"* yazılışı "yüksek sesli" anlamındaki *loud* kelimesiyle karıştırılabileceğinden *"Loıd / Loud (o-u arası)"* şeklinde not düşmek daha doğrudur. Gemini'nin büyük harfle hece vurgusu (*di-FOLT, kın-Dİ-şın*) telaffuz doğruluğu açısından daha başarılı bulunmuştur.
* **Genel Çıkarım:** Sıfırdan başlayan biri için ChatGPT'nin listesi ilk adımı atmak adına çok rahat ve basit kalırken, gerçekten Python hata mesajlarını ve oyun ayarlarını anlamak için Gemini'nin kelime seçimi amaca daha uygundur.
