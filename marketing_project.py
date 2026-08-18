import pandas as pd

# Veri setlerini içeri aktarıyoruz
df_meta = pd.read_csv(r'C:\Users\Kurtu\OneDrive\Masaüstü\tekrarpy\proje1\dataset\meta_ads_ham.csv')
df_ads = pd.read_csv(r'C:\Users\Kurtu\OneDrive\Masaüstü\tekrarpy\proje1\dataset\google_ads_ham.csv')

# İki tabloyu birleştirebilmek için Meta verisindeki kolonları Google Ads yapısına uyarlıyoruz
df_meta.rename(columns={
    'Sonuc': 'donusum',
    'Tarih': 'tarih',
    'Kampanya': 'kampanya_adi',
    'Harcanan_Tutar': 'harcama',
    'Erisim': 'gosterim',
    'Tiklanma': 'tiklama'
}, inplace=True)

# Google Ads'teki harcama sütununda bulunan dolar işaretini temizle (sayıya çevirirken hata vermemesi için)
df_ads["harcama"] = df_ads["harcama"].str.replace("$", "", regex=False)

# Tarihleri standart datetime formatına çevir
df_meta["tarih"] = pd.to_datetime(df_meta["tarih"], dayfirst=True)
df_ads["tarih"] = pd.to_datetime(df_ads["tarih"])

# Birleştirme öncesi hangi verinin hangi platformdan geldiğini işaretleyelim
df_meta["platform"] = "Meta"
df_ads["platform"] = "Google"

# Tabloları birleştir (indexlerin birbirine girmemesi için ignore_index kullandık)
df_ortak = pd.concat([df_meta, df_ads], ignore_index=True)

# Tıklaması olmayan verisiz satırları atıyoruz, dönüşümü boş olanları ise 0 kabul ediyoruz
df_ortak = df_ortak.dropna(subset=["tiklama"])
df_ortak["donusum"] = df_ortak["donusum"].fillna(0)

# Hesaplama yapabilmek için ilgili kolonları sayısal tipe zorluyoruz
df_ortak["harcama"] = pd.to_numeric(df_ortak["harcama"], errors='coerce')
df_ortak["tiklama"] = pd.to_numeric(df_ortak["tiklama"], errors='coerce')
df_ortak["gosterim"] = pd.to_numeric(df_ortak["gosterim"], errors='coerce')

# Kampanya isimlerindeki gereksiz boşlukları ve harf tutarsızlıklarını standartlaştır
df_ortak["kampanya_adi"] = df_ortak["kampanya_adi"].str.strip().str.upper()
df_ortak["kampanya_adi"] = df_ortak["kampanya_adi"].str.replace(" ", "_", regex=False)

# Varsa tekrar eden kayıtları temizle
df_ortak = df_ortak.drop_duplicates()

# Temel pazarlama metriklerinin hesaplanması
df_ortak["CPC"] = df_ortak["harcama"] / df_ortak["tiklama"]
df_ortak["CTR"] = df_ortak["tiklama"] / df_ortak["gosterim"]
df_ortak["CPM"] = (df_ortak["harcama"] / df_ortak["gosterim"]) * 1000

# Veri tipleri ve null durumları için bir kontrol
print("--- Veri Seti Bilgisi ---")
print(df_ortak.info())
print("\n--- Tekrar Eden Satır Sayısı ---")
print(df_ortak.duplicated().sum())

# Kampanya ve platform bazında kırılım oluşturarak metriklerin ortalama ve toplamlarını alıyoruz
platform_ozeti = df_ortak.groupby(["platform", "kampanya_adi"]).agg(
    ortalama_cpc=("CPC", "mean"),
    ortalama_ctr=("CTR", "mean"),
    ortalama_cpm=("CPM", "mean"),
    toplam_harcama=("harcama", "sum"),
    toplam_donusum=("donusum", "sum")
)

# Son CPA hesaplaması
platform_ozeti["ortalama_cpa"] = platform_ozeti["toplam_harcama"] / platform_ozeti["toplam_donusum"]

# En yüksek CPA (en maliyetli/kötü performans) en üstte çıkacak şekilde sıralayıp ekrana basıyoruz
print("\n--- Kampanya Performans Özeti ---")
print(platform_ozeti.sort_values("ortalama_cpa", ascending=False))