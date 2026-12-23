# Film Arşivi REST API

## Proje amacı

Film Arşivi, filmleri listelemek, başlıkta aramak ve kayıtları eklemek, görüntülemek, güncellemek veya silmek için hazırlanmış bir REST API'sidir. Python 3.11+, Flask ve SQLite (`sqlite3`) kullanır.

## Kurulum

Proje klasöründe sanal ortam oluşturup etkinleştirin, ardından bağımlılıkları yükleyin:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Windows PowerShell'de sanal ortamı etkinleştirmek için:

```powershell
.venv\Scripts\Activate.ps1
```

## Çalıştırma

Proje klasöründe Flask geliştirme sunucusunu başlatın:

```bash
flask --app app:create_app run --debug
```

API varsayılan olarak `http://127.0.0.1:5000` adresinde çalışır. Veritabanı yoksa uygulama başlangıcında otomatik oluşturulur; varsayılan dosya `instance/film.sqlite3` konumundadır. Uygulama fabrikasına `db_yolu` vererek farklı bir SQLite dosyası seçebilirsiniz.

## Testler

Proje kök klasöründen pytest testlerini çalıştırın:

```bash
pytest
```

## Endpoint'ler

| Metot | Yol | Açıklama | Başarılı durum kodu | Hata durum kodları |
|---|---|---|---:|---|
| GET | `/` | API adını ve endpoint listesini döndürür. | 200 | — |
| GET | `/api/filmler` | Filmleri listeler. `?q=metin` ile başlıkta, büyük/küçük harfe duyarsız arama yapar. | 200 | — |
| GET | `/api/filmler/<id>` | Belirtilen filmi döndürür. | 200 | 404 |
| POST | `/api/filmler` | Yeni film oluşturur. | 201 | 400 |
| PUT | `/api/filmler/<id>` | Filmi tam olarak günceller. | 200 | 400, 404 |
| DELETE | `/api/filmler/<id>` | Filmi siler. Yanıt gövdesi yoktur. | 204 | 404 |

Hata yanıtları `{"hata": "açıklama"}` biçimindedir. Geçersiz istekler `400`, bulunmayan kaynaklar `404`, desteklenmeyen HTTP metotları `405` ve beklenmeyen sunucu hataları `500` döndürür.

## GitHub

[GitHub deposu](https://github.com/huzeyfex/Film)