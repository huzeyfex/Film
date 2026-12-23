# Test Notları

| Test | Senaryo | Gerçekleşen sonuç | Geçti/Kaldı |
|---|---|---|---|
| T1 | Boş film listesinde `GET /api/filmler` isteğinin `200` ve `[]` döndürmesi |  |  |
| T2 | Geçerli `POST /api/filmler` isteğinin `201` ve oluşturulan film kaydını döndürmesi |  |  |
| T3 | `baslik` olmadan yapılan POST isteğinin `400` döndürmesi |  |  |
| T4 | `GET /api/filmler/9999` isteğinin `404` döndürmesi |  |  |
| T5 | PUT ile `yonetmen` alanını değiştirme ve GET ile değişikliği doğrulama |  |  |
| T6 | DELETE isteğinin `204`, ardından GET isteğinin `404` döndürmesi |  |  |
| T7 | Karışık harfli `q` aramasının yalnızca eşleşen filmleri döndürmesi |  |  |
| T8 | Aynı veritabanıyla uygulama yeniden oluşturulduğunda kaydın korunması |  |  |
| T9 | Bozuk JSON içeren POST isteğinin `400` döndürmesi |  |  |
| T10 | `GET /` yanıtında API adının ve endpoint listesinin bulunması |  |  |
