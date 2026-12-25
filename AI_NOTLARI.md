# AI Kullanım Notları: Film Arşivi API

Promptlar Claude yardımıyla hazırlanmış ve kod üreten yapay zekâ aracına gönderilmiştir. Promptların gönderildiği tarihler ile kod üreten aracın adı kayıtlı olmadığından bu bilgiler belirtilmemiştir.

## Prompt 1: Plan ve endpoint tasarımı

- **Tarih:** Belirtilmedi
- **Araç:** Prompt hazırlığı için Claude; kod üreten araç belirtilmedi
- **Amaç:** Koda başlamadan proje planını çıkarmak
- **Promptun tam metni:**

```
Python 3.11+, Flask ve sqlite3 ile "Film Arşivi" REST API'si geliştireceğim. Bu bir üniversite final projesi, kod sade ve okunabilir olsun. Henüz kod yazma, sadece planı çıkar.

Kaynak: film. Alanlar: id (otomatik artan), baslik (zorunlu, en fazla 200 karakter), yonetmen (zorunlu), yapim_yili (isteğe bağlı, 1888 ile bu yıl arasında), olusturma (otomatik zaman damgası).

Endpointler: GET / (API adı ve endpoint listesi), GET /api/filmler (?q= ile başlıkta arama), GET /api/filmler/<id>, POST /api/filmler (201), PUT /api/filmler/<id> (200), DELETE /api/filmler/<id> (204).

Dosyalar: app.py, db.py, schema.sql, requirements.txt, tests/, README.md. Her dosyanın görevini ve her endpointin durum kodlarını tablo halinde açıkla.
```

- **Alınan yanıtın özeti:**

Depoda yalnızca tek satırlık README.md olduğu görüldü. Route'ların app.py içinde, SQLite işlemlerinin db.py içinde tutulması önerildi. Dosya görevleri: app.py (endpointler, doğrulama, durum kodları), db.py (bağlantı, şema kurulumu, parametreli sorgular), schema.sql (film tablosu), requirements.txt (Flask, pytest), tests/ (geçici veritabanıyla testler), README.md (kurulum ve kullanım).

Durum kodları: GET / 200; GET /api/filmler 200; GET /api/filmler/<id> 200, 404; POST 201, 400; PUT 200, 400, 404; DELETE 204, 404.

Uygulama adımları: şema, veritabanı katmanı, API davranışı, girdi doğrulama, testler, README.

- **Karar (kabul / reddetme / değiştirme):** Kabul edildi.
- **Gerekçe:** Sorumlulukları dosyalara ayıran plan mevcut projede uygulandı; endpoint ve durum kodları şartnameyle uyumlu.

## Prompt 2: Veritabanı şeması ve bağlantısı

- **Tarih:** Belirtilmedi
- **Araç:** Prompt hazırlığı için Claude; kod üreten araç belirtilmedi
- **Amaç:** Şemayı ve veritabanı bağlantısını oluşturmak
- **Promptun tam metni:**

```
Plana göre schema.sql, db.py ve requirements.txt dosyalarını yaz. Tablo adı film olsun. Veritabanı yolu dışarıdan ayarlanabilsin ki testler ayrı bir veritabanı kullansın. Bağlantı her istek sonunda gerçekten kapatılsın (Flask g ve teardown_appcontext). Tablo yoksa uygulama açılırken oluşturulsun, mevcut veriler silinmesin.
```

- **Alınan yanıtın özeti:**

schema.sql film tablosunu IF NOT EXISTS ile oluşturuyor; mevcut kayıtları silmiyor. db.py veritabanı yolunu Flask yapılandırmasından alıyor (varsayılan instance/film.sqlite3), bağlantıyı g üzerinde tutup teardown_appcontext ile kapatıyor. requirements.txt Flask ve pytest içeriyor. Bağlantı kapanışı ve kalıcılık geçici veritabanında doğrulandı. Yıl üst sınırı API katmanında denetlenmeli.

- **Karar (kabul / reddetme / değiştirme):** Kabul edildi.
- **Gerekçe:** Veritabanı yolu uygulama fabrikasına geçirilebiliyor; şema mevcut kayıtları koruyor ve istek bağlamında açılan bağlantı teardown sırasında kapatılıyor.

## Prompt 3: CRUD ve arama

- **Tarih:** Belirtilmedi
- **Araç:** Prompt hazırlığı için Claude; kod üreten araç belirtilmedi
- **Amaç:** Endpointleri yazmak
- **Promptun tam metni:**

```
Şimdi app.py dosyasını create_app(db_yolu=None) yapısıyla yaz ve tüm endpointleri ekle. SQL sorguları parametreli olsun. Liste yanıtı doğrudan JSON dizisi olsun. PUT tam güncelleme yapsın, id ve olusturma değişmesin. Arama büyük/küçük harfe duyarsız olsun ve Türkçe İ, I, ı, i harflerinde de çalışsın (SQLite LOWER bunu yapmaz). q boşsa tüm kayıtlar dönsün. JSON yanıtlarda Türkçe karakterler düzgün görünsün.
```

- **Alınan yanıtın özeti:**

app.py eklendi. create_app(db_yolu=None) veritabanı yolunu yapılandırıyor ve tüm endpointleri sağlıyor. Liste doğrudan JSON dizisi; boş q tüm kayıtları döndürüyor. Arama Unicode casefold ile İ, I, ı, i harflerini eşleştiriyor ve parametreli SQL kullanıyor. PUT tam güncelleme yapıyor; yapim_yili gönderilmezse null oluyor, id ve olusturma korunuyor. Durum kodları 200, 201, 204, 400, 404. Flask test istemcisiyle kontrol edildi.

- **Karar (kabul / reddetme / değiştirme):** Kabul edildi.
- **Gerekçe:** İstenen CRUD davranışları mevcut. Türkçe harf duyarsız araması SQLite `LOWER` yerine Unicode normalizasyonu ve `casefold` ile yapılıyor; sorgular parametreli.

## Prompt 4: Doğrulama ve hata yönetimi

- **Tarih:** Belirtilmedi
- **Araç:** Prompt hazırlığı için Claude; kod üreten araç belirtilmedi
- **Amaç:** Hatalı istekleri yönetmek
- **Promptun tam metni:**

```
Doğrulama ve hata yönetimini ekle. Şu durumlar 400 dönsün: bozuk JSON, JSON nesnesi olmayan gövde, eksik baslik veya yonetmen, metin olmayan ya da sadece boşluk olan değer, 200 karakteri aşan baslik, tam sayı olmayan (true/false dahil) veya aralık dışı yapim_yili. Olmayan id 404 dönsün. 404, 405 ve 500 dahil tüm hatalar {"hata": "açıklama"} biçiminde JSON olsun. Doğrulama ayrı bir fonksiyonda olsun ve POST ile PUT onu ortak kullansın.
```

- **Alınan yanıtın özeti:**

POST ve PUT aynı doğrulama fonksiyonunu kullanıyor. Hatalı girdiler 400, bulunmayan kayıtlar 404 dönüyor. 404, 405 ve 500 yanıtları {"hata": "..."} biçiminde JSON; sunucu hatası ayrıntıları yanıta eklenmeden loglanıyor. test_app.py eklendi, 20 test geçti.

- **Karar (kabul / reddetme / değiştirme):** Kabul edildi.
- **Gerekçe:** Ortak `_film_data` fonksiyonu POST ve PUT için aynı kuralları uygular. Hata yanıtları istenen JSON biçimindedir ve beklenmeyen hata ayrıntıları yanıta sızdırılmaz.

## Prompt 5: Testler

- **Tarih:** Belirtilmedi
- **Araç:** Prompt hazırlığı için Claude; kod üreten araç belirtilmedi
- **Amaç:** T1-T10 senaryolarını pytest ile yazmak
- **Promptun tam metni:**

```
tests/ klasörüne pytest testleri yaz. Her test tmp_path ile ayrı bir veritabanı kullansın. Test adları t1-t10 ile eşleşsin:
T1 boş listede GET 200 ve []
T2 geçerli POST 201, yanıtta id ve kayıt
T3 baslik olmadan POST 400
T4 GET /api/filmler/9999 404
T5 PUT ile yonetmen değiştir, GET ile doğrula
T6 DELETE 204, sonra GET 404
T7 ?q= ile karışık harfli parça arama, sadece eşleşenler
T8 aynı veritabanıyla uygulamayı yeniden oluştur, kayıt korunsun
T9 bozuk JSON ile POST 400
T10 GET / 200, API adı ve endpoint listesi
Testleri çalıştırma komutunu da yaz.
```

- **Alınan yanıtın özeti:**

T1–T10 testleri test_t1_t10.py dosyasına eklendi. Her test tmp_path altında ayrı veritabanı kullanıyor; T8 iki uygulama örneğiyle kalıcılığı doğruluyor. Toplam 30 test geçti. Komut: python -m pytest -q tests/

- **Karar (kabul / reddetme / değiştirme):** Kabul edildi.
- **Gerekçe:** T1–T10 senaryoları `tests/test_t1_t10.py` içinde ayrı geçici veritabanlarıyla yer alıyor. `tests/test_app.py` ayrıca doğrulama ve hata yanıtlarını kapsıyor. Test komutu `python -m pytest -q tests/` şeklindedir.

## Prompt 6: Kod gözden geçirme

- **Tarih:** Belirtilmedi
- **Araç:** Prompt hazırlığı için Claude; kod üreten araç belirtilmedi
- **Amaç:** Eksik olup olmadığını kontrol etmek
- **Promptun tam metni:**

```
Kodu şartnamedeki durum kodları ve bağlantı kapatma açısından gözden geçir, eksik varsa göster.
```

- **Alınan yanıtın özeti:**

İşlevsel bir eksik görülmedi. Durum kodları doğru, hata yanıtları JSON biçiminde, db.py bağlantıyı teardown_appcontext ile kapatıyor. Tek not: bağlantı kapanışını doğrulayan kalıcı bir pytest testi yok; eklenmesi faydalı olur. Dosyalarda değişiklik yapılmadı.

- **Karar (kabul / reddetme / değiştirme):** İnceleme sonucu kabul edildi; test önerisi not edildi ancak uygulanmadı.
- **Gerekçe:** Kod ve mevcut testler ana şartları karşılıyor. Bununla birlikte bağlantının kapandığını doğrudan doğrulayan kalıcı bir pytest testi mevcut değil; bu, sonraki iyileştirme olarak bırakıldı.

## Prompt 7: Belgeler

- **Tarih:** Belirtilmedi
- **Araç:** Prompt hazırlığı için Claude; kod üreten araç belirtilmedi
- **Amaç:** README ve test notlarını hazırlamak
- **Promptun tam metni:**

```
README.md yaz: proje amacı, kurulum (pip install -r requirements.txt), çalıştırma, test (pytest), endpoint tablosu, GitHub bağlantısı [ADRES]. Ayrıca T1-T10 için TEST_NOTLARI.md tablosu hazırla; "gerçekleşen sonuç" ve "geçti/kaldı" sütunlarını boş bırak.
```

- **Alınan yanıtın özeti:**

README.md kurulum, çalıştırma, test komutu, endpoint tablosu ve GitHub bağlantısıyla güncellendi. T1–T10 test notları tablosu oluşturuldu; gerçekleşen sonuç ve geçti/kaldı sütunları boş bırakıldı.

- **Karar (kabul / reddetme / değiştirme):** Kabul edildi.
- **Gerekçe:** README kurulum, çalıştırma, test, endpoint ve depo bağlantısı bilgilerini içeriyor. Test notları belgesi de T1–T10 senaryolarını kaydetmek için oluşturuldu.

## Kod açıklamaları

### 1. Route fonksiyonu (POST)

**Dosya:** `app.py`

```python
@app.post("/api/filmler")
def film_ekle():
    film, error = _film_data(request.get_json(silent=True))
    if error:
        return _error(error, 400)

    connection = _get_db()
    cursor = connection.execute(
        "INSERT INTO film (baslik, yonetmen, yapim_yili) "
        "VALUES (?, ?, ?)",
        (film["baslik"], film["yonetmen"], film["yapim_yili"]),
    )
    connection.commit()
    row = connection.execute(
        "SELECT id, baslik, yonetmen, yapim_yili, olusturma "
        "FROM film WHERE id = ?",
        (cursor.lastrowid,),
    ).fetchone()
    return jsonify(dict(row)), 201
```

**Açıklama:** Route önce gelen JSON içeriğini ortak doğrulama fonksiyonuna gönderir. Veri geçersizse 400 durum kodlu JSON hata yanıtı verir. Veri geçerliyse film bilgilerini parametreli SQL sorgusuyla ekler, işlemi kaydeder ve oluşturulan kaydı 201 durum koduyla döndürür.

### 2. Doğrulama koşulu: yapım yılı

**Dosya:** `app.py`

```python
yapim_yili = payload.get("yapim_yili")
if yapim_yili is not None:
    if isinstance(yapim_yili, bool) or not isinstance(yapim_yili, int):
        return None, "'yapim_yili' tam sayı veya null olmalıdır."
    if not 1888 <= yapim_yili <= date.today().year:
        return None, "'yapim_yili' 1888 ile içinde bulunulan yıl arasında olmalıdır."
```

**Açıklama:** Yapım yılı isteğe bağlıdır; `null` kabul edilir. Değer verilirse tam sayı olmalı ve 1888 ile içinde bulunulan yıl arasında kalmalıdır. Python'da boolean değerler tam sayı türünün alt sınıfı olduğundan `true` ve `false` ayrıca reddedilir.
