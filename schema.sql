CREATE TABLE IF NOT EXISTS film (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    baslik TEXT NOT NULL CHECK (length(trim(baslik)) BETWEEN 1 AND 200),
    yonetmen TEXT NOT NULL CHECK (length(trim(yonetmen)) > 0),
    yapim_yili INTEGER CHECK (
        yapim_yili IS NULL
        OR (typeof(yapim_yili) = 'integer' AND yapim_yili >= 1888)
    ),
    olusturma TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
