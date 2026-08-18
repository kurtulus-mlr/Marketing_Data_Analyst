# Kampanya Performans Analizi: Google Ads vs Meta Ads

## Proje Özeti

Bu proje, farklı reklam platformlarından (Google Ads ve Meta Ads) gelen kampanya verilerini birleştirerek, hangi platformun ve hangi kampanyanın bütçeyi daha verimli kullandığını tespit etmeyi amaçlar. Amaç sadece veriyi göstermek değil, **veriden bir bütçe optimizasyon önerisi çıkarmaktır.**

## İş Problemi

Bir e-ticaret şirketi hem Google Ads hem Meta Ads üzerinden reklam veriyor. Her platformdan ayrı formatlarda, farklı kolon isimleriyle ham veri geliyor. Soru şu: **Elimizdeki sınırlı bütçeyi hangi platforma ve hangi kampanyaya öncelik vererek dağıtmalıyız?**

## Veri Seti

- `google_ads_ham.csv` — Google Ads kampanya verisi (tarih, kampanya, harcama, gösterim, tıklama, dönüşüm)
- `meta_ads_ham.csv` — Meta Ads kampanya verisi (farklı kolon isimleriyle, farklı tarih formatıyla)

İki veri seti de gerçek hayattaki gibi "kirli" veri içerir: eksik değerler, tutarsız kampanya isimlendirmesi (büyük/küçük harf, fazladan boşluk), farklı tarih formatları ve tekrar eden satırlar.

## Kullanılan Yöntem

1. **Veri Temizleme**
   - Kolon isimleri iki tablo arasında eşitlendi
   - `$` işareti ve para birimi formatındaki harcama verisi sayısal tipe çevrildi
   - Google (`YYYY-MM-DD`) ve Meta (`GG/AA/YYYY`) farklı tarih formatları doğru şekilde tarih tipine dönüştürüldü
   - Kampanya isimlerindeki tutarsızlıklar (boşluk, büyük/küçük harf) standartlaştırıldı
   - Eksik değerler kolonun anlamına göre farklı ele alındı: `tiklama` kolonundaki eksik satırlar silindi (veri güvenilirliği şüpheli), `donusum` kolonundaki eksikler `0` ile dolduruldu (gerçek hayatta anlamlı bir varsayım — "dönüşüm olmadı")
   - Tekrar eden (duplicate) satırlar temizlendi

2. **Metrik Hesaplama**
   - CTR (Tıklama Oranı), CPC (Tıklama Başı Maliyet), CPM (Bin Gösterim Maliyeti), CPA (Dönüşüm Başı Maliyet) hesaplandı
   - CPA hesaplanırken satır bazında değil, **toplam harcama / toplam dönüşüm** mantığıyla hesaplandı — bu, sıfır dönüşümlü kampanyaların ortalamayı bozmasını (sonsuz/anlamsız sonuç üretmesini) önledi

3. **Analiz**
   - Platform bazında genel karşılaştırma yapıldı
   - Platform + Kampanya kombinasyonu bazında detaylı kırılım çıkarıldı

## Temel Bulgular

- Genel bakışta Meta Ads (23.23 TL CPA), Google Ads'e (29.78 TL CPA) göre daha verimli görünüyor.
- **Ancak kampanya bazında incelendiğinde**, bu farkın Google'ın tüm kampanyalarından değil, **tek bir kampanyadan** (Yaz_Indirimi, 49.32 TL CPA) kaynaklandığı görüldü. Google'ın diğer kampanyaları (örn. Yeni_Sezon, 22.79 TL CPA) aslında Meta'nın genel ortalamasından bile daha iyi performans gösteriyor.
- En iyi performans gösteren kombinasyon **Meta — Retargeting** kampanyası (14.17 TL CPA) oldu; bu, pazarlama teorisiyle de tutarlı çünkü retargeting zaten markayla önceden etkileşime girmiş, dönüşüm ihtimali daha yüksek bir kitleyi hedefliyor.

## Sonuç ve Öneri

Genel platform karşılaştırması yanıltıcı olabiliyor — "Google kötü performans gösteriyor" demek yerine, "**Google'ın Yaz_Indirimi kampanyası bütçeyi verimsiz kullanıyor**" demek çok daha doğru ve aksiyona dönüştürülebilir bir tespit. Öneri: bütçenin platform bazında değil, **kampanya bazında** yeniden değerlendirilmesi; özellikle Yaz_Indirimi kampanyasının ya durdurulması ya da hedef kitle/reklam metni açısından gözden geçirilmesi.

## Kullanılan Araçlar

- Python
- Pandas

## Nasıl Çalıştırılır

```bash
pip install pandas
python analiz.py
```

Veri dosyalarının (`dataset/` klasörü) proje ile aynı dizinde olduğundan emin olun.

## Geliştirme Fikirleri (Sonraki Adımlar)

- Matplotlib/Seaborn ile CPA karşılaştırmasını görselleştirme
- SQL versiyonu ile aynı analizi tekrar üretme
- Gerçek bir landing page/dönüşüm verisiyle zenginleştirme
