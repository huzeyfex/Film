# Test Notları

| Test | Senaryo | Gerçekleşen sonuç | Geçti/Kaldı |
|---|---|---|---|
| T1 | Boş film listesinde `GET /api/filmler` isteğinin `200` ve `[]` döndürmesi |Geçti|
| T2 | Geçerli `POST /api/filmler` isteğinin `201` ve oluşturulan film kaydını döndürmesi 
|Geçti|
| T3 | `baslik` olmadan yapılan POST isteğinin `400` döndürmesi |Geçti|
| T4 | `GET /api/filmler/9999` isteğinin `404` döndürmesi |Geçti|
| T5 | PUT ile `yonetmen` alanını değiştirme ve GET ile değişikliği doğrulama |Geçti|
| T6 | DELETE isteğinin `204`, ardından GET isteğinin `404` döndürmesi |Geçti|
| T7 | Karışık harfli `q` aramasının yalnızca eşleşen filmleri döndürmesi |Geçti|
| T8 | Aynı veritabanıyla uygulama yeniden oluşturulduğunda kaydın korunması |Geçti|
| T9 | Bozuk JSON içeren POST isteğinin `400` döndürmesi |Geçti|
| T10 | `GET /` yanıtında API adının ve endpoint listesinin bulunması |Geçti|
