# Kickstarter Bağımsız (Indie) Oyun Projelerinde Fonlanma Başarısı ve Risk Analizi

## Proje Amacı
Bu projenin amacı; bağımsız (indie) oyun geliştiricilerinin Kickstarter platformunda açacakları yeni oyun kampanyalarının fonlanma başarı ihtimalini ve risklerini makine öğrenmesi modelleriyle tahmin etmektir. Böylece hatalı bütçe ve kampanya süresi kararlarından kaynaklanan başarısızlık risklerinin en aza indirilmesi hedeflenmektedir.

## Problem ve Hedef Kullanıcı
- **Problem:** Bağımız oyun geliştiricileri finansal bütçe yetersizliğinden dolayı projelerini tamamlayamamaktadır. Kitlesel fonlama sitelerinde açılan kampanyaların büyük kısmı ise yanlış bütçe hedefi ve kampanya süresi seçimi gibi risk faktörleri yüzünden başarısızlıkla sonuçlanmaktadır.
- **Hedef Kullanıcı:** Kısıtlı bütçeyle oyun geliştiren ve Kickstarter platformundan destek arayan bağımsız oyun stüdyoları ve bireysel yazılımcılar.

## Kullanılacak Veri Seti
- **Veri Seti:** Kaggle üzerinden alınan "Kickstarter Projects" veri seti.
- **İncelenecek Özellikler:** Oyun kategorisi, hedef bütçe, ülke ve kampanya süresi.
- **Tahmin Edilecek Çıktı (Hedef):** Proje Durumu (Başarılı / Başarısız)
- **Kullanım Lisansı:** CC BY-NC-SA 4.0 (Kaynak göstermek ve eser sahibine atıf yapmak şartıyla ücretsiz akademik kullanım lisansı, ticari amaçla kullanılamaz)

## Kapsam
Proje 14 haftalık süre içinde şu aşamaları tamamlayacaktır:
- Veri setinin indirilmesi ve EDA yapılarak eksik/hatalı satırların temizlenmesi.
- Veri sızıntısını engellemek için verinin %80 Eğitim %20 Test olarak ayrılması.
- Metinsel oyun kategorilerinin bilgisayarın anlayacağı sayısal verilere dönüştürülmesi.
- Logistic Regression, Random Forest ve Gradient Boosting makine öğrenmesi algoritmalarının eğitimi.
- Modellerin başarılarının sadece genel doğruluk oranıyla değil; Precision, Recall ve F1-Score metrikleriyle karşılaştırılması.
- **[Fonksiyonel Olmayan Gereksinim]:** Yazılan Python kodunun Google Colab ve Gradio arayüzünde 2 saniyenin altında kararlı ve hızlı tahmin üretmesi.

## Kapsam Dışı
- Canlı internet sitesinden anlık veri çekilmeyecektir. Tamamen indirilmiş mevcut veri seti kullanılacaktır.

## Varsayımlar
- Veri setinde yer alan geçmiş Kickstarter projelerinin fonlanma durumlarının (Başarılı/Başarısız) doğru etiketlendiği varsayılmıştır.
- Oyun kategorileri, hedef bütçe ve kampanya sürelerinin fonlanma başarısı üzerinde anlamlı birer ayırt edici özellik (feature) olduğu varsayılmaktadır.

## Ekip ve Roller
- **Azra Naz Savcı** · Developer (Geliştirici / Kod Sorumlusu) · @sonderNverse
- **AyşegülSencer** · İş Analisti (Süreç ve İletişim Sorumlusu) · @SleepyGoat7
- **Hatice Sevde Nurlu** · Tester & Dokümantasyon (Kalite ve Rapor Sorumlusu) · @sevdenurlu

# Kickstarter Indie Oyunlarında Fonlanma Başarısı ve Risk Analizi

## 1. Veri Seti Erişim Kılavuzu ve Veri Kataloğu
## Veri Seti Erişim Kılavuzu ve Veri Kataloğu
-**Veri Seti Kaynağı (Kaggle):** [ https://www.kaggle.com/datasets/kemical/kickstarter-projects ] 
-**Lisans Bilgisi:** Bu veri seti **CC BY-NC-SA 4.0** (Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International) lisansı ile korunmaktadır.

### Veri Değişkenleri Kataloğu (Data Dictionary)
Veri setimizdeki ana sütunların açıklamaları şunlardır:

| Sütun Adı | Veri Tipi | Açıklama |
| :--- | :--- | :--- |
| `ID` | Integer / String | Projeye ait benzersiz tanımlayıcı numara. |
| `name` | Text / String | Kickstarter'da yayınlanan projenin/oyunun adı. |
| `category` | Categorical | Projenin ait olduğu alt kategori (örn. Video Games, Tabletop Games). |
| `main_category` | Categorical | Projenin ana kategorisi (örn. Games, Technology, Film & Video). |
| `currency` | Categorical | Kampanyada hedeflenen para birimi (USD, GBP, EUR vb.). |
| `deadline` | Date / Time | Kampanyanın sonlanma/bitiş tarihi. |
| `goal` | Numeric (Float) | Proje için hedeflenen orijinal bütçe miktarı. |
| `launched` | Date / Time | Kampanyanın başlatıldığı/yayına girdiği tarih. |
| `pledged` | Numeric (Float) | Toplanan toplam fon miktarı (orijinal para biriminde). |
| `state` | Categorical | Kampanyanın son durumu (successful, failed, canceled, live, suspended). |
| `backers` | Integer | Kampanyaya destek veren / bağış yapan toplam kişi sayısı. |
| `country` | Categorical | Kampanyanın başlatıldığı ülke kodu (US, GB, CA vb.). |
| `usd_pledged_real` | Numeric (Float) | Toplanan fonun USD (Amerikan Doları) cinsinden dönüştürülmüş reel değeri. |
| `usd_goal_real` | Numeric (Float) | Hedef bütçenin USD cinsinden dönüştürülmüş reel değeri. |

## 2. Ön Literatür Taraması Tablosu

Kitlesel fonlama (crowdfunding) platformlarındaki projelerin başarısını etkileyen faktörler ve tahminleme yöntemleri üzerine yapılan temel akademik çalışmalar:

| Çalışma / Yazar | Araştırma Problemi | Kullanılan Veri Seti | Uygulanan Yöntem(ler) | Sınırlamalar ve Bulgular |
| :--- | :--- | :--- | :--- | :--- |
| **Mollick, E. (2014)**<br>*(The Dynamics of Crowdfunding)* | Kitlesel fonlama projelerinde başarıyı belirleyen temel dinamiklerin tespiti. | Kickstarter platformuna ait 48.000+ proje verisi | Tanımlayıcı İstatistikler, Regresyon Analizi | Proje hedef bütçesinin ve kampanya süresinin başarı üzerinde doğrudan etkili olduğu görülmüştür. |
| **Skirnevskiy vd. (2017)**<br>*(The entrepreneur matters...)* | Proje özelliklerinin ve kategorik dinamiklerin kitlesel fonlama başarısına etkisi. | Kickstarter Kampanya Arşivleri | İstatistiksel Korelasyon ve Regresyon Modelleri | Finansal hedeflerin yanı sıra kategori bazlı nitel etkenlerin de başarı oranını değiştirdiği kanıtlanmıştır. |
| **Etter, V. vd. (2013)**<br>*(Launch hard or go home: Predicting success on Kickstarter)* | Kickstarter projelerinin fonlanma başarısının istatistiksel olarak önceden tahmini. | Kickstarter Kapsamlı Veri Havuzu | Olasılıksal Modelleme ve Tahminleme | Hedef bütçe büyüklüğünün başarı ihtimalini ters yönde etkileyebileceği, doğru sınıflandırma gerektirdiği vurgulanmıştır. |

## 3. İlk Yöntem Gerekçesi (Baseline Model Seçimleri)

Projemizde bağımsız oyunların fonlanma başarısını tahmin etmek ve risk analizi yapmak amacıyla başlangıç modelleri (baseline) olarak **Logistic Regression**, **Random Forest** ve **Gradient Boosting** algoritmaları seçilmiştir. 

* **Akademik Gerekçe:** **Logistic Regression**, sınıflandırma problemlerinde doğrusal ilişkileri açıklayabilen yüksek yorumlanabilirliğe sahip temel bir referans model sunarken; **Random Forest** ve **Gradient Boosting** gibi topluluk (ensemble) öğrenme yöntemleri, oyun bütçesi, kategori ve süre gibi değişkenler arasındaki karmaşık ve doğrusal olmayan (non-linear) örüntüleri yüksek doğrulukla yakalayabilmektedir. Bu sayede modellerin performansları karşılaştırılarak en güvenilir risk analiz altyapısı kurulacaktır.


## 5. Hafta: Sistem Tasarımı ve UML Diyagramları

Projenin mimari yapısını, aktör etkileşimlerini ve veri işleme akışını belgelemek amacıyla UML diyagramları oluşturulmuştur.

### 1. Kullanım Durumu (Use Case) Diyagramı
Sistem sınırları içerisinde **Veri Analisti** aktörünün veri çekme, temizleme, eğitim/test bölme ve model eğitimi süreçleriyle etkileşimini gösterir.
![Use Case Diyagramı](docs/uml/use_case.png)

### 2. Sınıf (Class) Diyagramı
Kickstarter veri seti varlıklarını (`Proje`, `Kampanya Dönemi`, `Model Metrikleri`) ve aralarındaki çokluk ilişkilerini tanımlar.
![Class Diyagramı](docs/uml/class_diagram.png)

### 3. Aktivite (Activity) Diyagramı
Veri sızıntısını (Data Leakage) önlemek için ön işleme adımlarından önce `%80 eğitim / %20 test` bölünmesini uygulayan modelleme iş akışını gösterir.
![Activity Diyagramı](docs/uml/activity_diagram.png)

## 🔗 Google Colab Analiz Bağlantısı ve Özet
* **Google Colab Notebook:** [Analiz Defterini Aç](https://colab.research.google.com/drive/1R2xrXNEmRhAomDikI9tW33SDqKbvYZIv?usp=sharing)
* **Analiz Özeti:** Kickstarter veri seti okunarak eksik değer kontrolleri, temel özet istatistikleri ve fonlanma durumu dağılım grafiği üretilmiş; veri sızıntısını önlemek amacıyla veri seti %80 eğitim ve %20 test kümelerine ayrılmıştır. Elde edilen özet çıktılar ve dağılım grafiği, sonraki modelleme adımları için temel referansı oluşturmaktadır.

## Araçlar ve Yapay Zekâ Kullanımı
Bu projenin veri analizi, makine öğrenmesi modellemesi ve Gradio arayüz geliştirme süreçlerinde Python (`pandas`, `scikit-learn`, `gradio`) kütüphaneleri kullanılmıştır. Kodlama ve dokümantasyon aşamalarında yapay zekâ araçlarından (LLM) yardım alınmıştır. Üretilen tüm kodlar ve model çıktıları ekip tarafından test edilip doğrulanmıştır.

## 📁 Proje Klasör Yapısı

* `analiz.ipynb` — Veri temizleme, model eğitimi, Gradio arayüzü ve testlerin yer aldığı ana çalışma defteri.
* `tests/test_kickstarter.py` — Birim, sınır değer, hata kontrolü, entegrasyon ve performans testlerini içeren `Pytest` dosyası.
* `requirements.txt` — Projede kullanılan Python kütüphaneleri.
* `docs/` — Proje dokümantasyonu ve sistem tasarım diyagramları.
* `LICENSE` — Kodların hangi koşullarla paylaşılabileceğini ve kullanılabileceğini belirleyen MIT lisans metni.
* `notebooks/` — Proje geliştirme sürecine ait çalışma defterleri.
* `outputs/` — Model performans metrikleri, Gradio arayüzü ve test çıktılarının görselleri.

## Kullanılan Kütüphaneler ve Çalıştırma Adımları

Bu projede Python dilinde şu kütüphaneler kullanılmıştır: `pandas`, `matplotlib`, `scikit-learn`, `gradio`, `pytest`.

### Nasıl Çalıştırılır?
1. Gerekli kütüphaneleri yükleyin:
   ```bash
   pip install -r requirements.txt
   ```
2. **Analiz ve Arayüz:** `analiz.ipynb` dosyasını Google Colab üzerinde açıp hücreleri yukarıdan aşağıya çalıştırın.
3. **Testler:** Doğrulama testlerini çalıştırmak için terminalde şu komutu yazın:
   ```bash
   pytest -v
   ```
   
## Örnek Çıktılar ve Final Bulguları

* **Veri Sızıntısı Önlemi:** Kampanya tamamlandıktan sonra oluşan `pledged`, `usd_pledged_real` ve `backers` sütunları model eğitiminden çıkarılıp yalnızca kampanya başlangıcında bilinen özellikler (`main_category`, `usd_goal_real`, `sure_gun`, `gunluk_butce`) kullanılmıştır.
* **Model Performansı:** Karşılaştırılan modeller (*Logistic Regression*, *Random Forest*, *Gradient Boosting*) arasında en yüksek başarıyı **%72,39 doğruluk (Accuracy)** ve **%77,85 F1-Score** ile **Gradient Boosting** algoritması sağlamıştır.
* **Gradio Web Arayüzü:** Kullanıcıların oyun kategorisi, hedef bütçe ($) ve kampanya süresi (gün) girerek 1 saniyenin altında (`~0.026 sn`) başarı olasılığı ve risk analizi alabildiği etkileşimli arayüz tamamlanmıştır.
* **Test Sonuçları (`Pytest`):** Birim (`test_birim_gunluk_butce`), sınır değer (`test_birim_sinir_degerler`), entegrasyon (`test_entegrasyon_model_tahmini`), kara kutu süre sınırları (`test_kara_kutu_sure_sinirlari`) ve sistem performans hızı (`test_sistem_performans_hizi`) testlerinden oluşan **5 test senaryosu** çalıştırılmış ve tamamı başarıyla geçmiştir (`5 passed`).

