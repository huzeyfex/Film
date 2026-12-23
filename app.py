from datetime import date
import unicodedata

from flask import Flask, jsonify, request
from werkzeug.exceptions import HTTPException

import db


def _search_normalize(value):
    normalized = unicodedata.normalize("NFC", value).casefold()
    return normalized.replace("i\u0307", "i").replace("ı", "i")


def _get_db():
    connection = db.get_db()
    connection.create_function("film_casefold", 1, _search_normalize)
    return connection


def _film_data(payload):
    if not isinstance(payload, dict):
        return None, "İstek gövdesi bir JSON nesnesi olmalıdır."

    baslik = payload.get("baslik")
    if not isinstance(baslik, str) or not baslik.strip():
        return None, "'baslik' boş olmayan bir metin olmalıdır."
    if len(baslik) > 200:
        return None, "'baslik' en fazla 200 karakter olabilir."

    yonetmen = payload.get("yonetmen")
    if not isinstance(yonetmen, str) or not yonetmen.strip():
        return None, "'yonetmen' boş olmayan bir metin olmalıdır."

    yapim_yili = payload.get("yapim_yili")
    if yapim_yili is not None:
        if isinstance(yapim_yili, bool) or not isinstance(yapim_yili, int):
            return None, "'yapim_yili' tam sayı veya null olmalıdır."
        if not 1888 <= yapim_yili <= date.today().year:
            return None, "'yapim_yili' 1888 ile içinde bulunulan yıl arasında olmalıdır."

    return {
        "baslik": baslik,
        "yonetmen": yonetmen,
        "yapim_yili": yapim_yili,
    }, None


def _error(message, status):
    return jsonify({"hata": message}), status


def create_app(db_yolu=None):
    app = Flask(__name__)
    if db_yolu is not None:
        app.config["DATABASE"] = db_yolu
    app.json.ensure_ascii = False
    db.init_app(app)

    @app.errorhandler(HTTPException)
    def handle_http_error(error):
        messages = {
            404: "İstenen kaynak bulunamadı.",
            405: "Bu HTTP yöntemi desteklenmiyor.",
        }
        return _error(
            messages.get(error.code, error.description),
            error.code,
        )

    @app.errorhandler(Exception)
    def handle_unexpected_error(error):
        app.logger.exception("Beklenmeyen uygulama hatası")
        return _error("Beklenmeyen bir sunucu hatası oluştu.", 500)

    @app.get("/")
    def index():
        return jsonify(
            {
                "api": "Film Arşivi API",
                "endpointler": [
                    {"method": "GET", "path": "/"},
                    {"method": "GET", "path": "/api/filmler"},
                    {"method": "GET", "path": "/api/filmler/<id>"},
                    {"method": "POST", "path": "/api/filmler"},
                    {"method": "PUT", "path": "/api/filmler/<id>"},
                    {"method": "DELETE", "path": "/api/filmler/<id>"},
                ],
            }
        )

    @app.get("/api/filmler")
    def film_listesi():
        connection = _get_db()
        query = request.args.get("q", "")
        if query == "":
            rows = connection.execute(
                "SELECT id, baslik, yonetmen, yapim_yili, olusturma "
                "FROM film ORDER BY id"
            ).fetchall()
        else:
            normalized_query = _search_normalize(query)
            escaped_query = (
                normalized_query.replace("!", "!!")
                .replace("%", "!%")
                .replace("_", "!_")
            )
            rows = connection.execute(
                "SELECT id, baslik, yonetmen, yapim_yili, olusturma "
                "FROM film WHERE film_casefold(baslik) LIKE ? ESCAPE '!' "
                "ORDER BY id",
                (f"%{escaped_query}%",),
            ).fetchall()
        return jsonify([dict(row) for row in rows])

    @app.get("/api/filmler/<int:film_id>")
    def film_detayi(film_id):
        row = _get_db().execute(
            "SELECT id, baslik, yonetmen, yapim_yili, olusturma "
            "FROM film WHERE id = ?",
            (film_id,),
        ).fetchone()
        if row is None:
            return _error("Film bulunamadı.", 404)
        return jsonify(dict(row))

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

    @app.put("/api/filmler/<int:film_id>")
    def film_guncelle(film_id):
        film, error = _film_data(request.get_json(silent=True))
        if error:
            return _error(error, 400)

        connection = _get_db()
        existing = connection.execute(
            "SELECT 1 FROM film WHERE id = ?",
            (film_id,),
        ).fetchone()
        if existing is None:
            return _error("Film bulunamadı.", 404)

        connection.execute(
            "UPDATE film SET baslik = ?, yonetmen = ?, yapim_yili = ? "
            "WHERE id = ?",
            (film["baslik"], film["yonetmen"], film["yapim_yili"], film_id),
        )
        connection.commit()
        row = connection.execute(
            "SELECT id, baslik, yonetmen, yapim_yili, olusturma "
            "FROM film WHERE id = ?",
            (film_id,),
        ).fetchone()
        return jsonify(dict(row))

    @app.delete("/api/filmler/<int:film_id>")
    def film_sil(film_id):
        connection = _get_db()
        cursor = connection.execute(
            "DELETE FROM film WHERE id = ?",
            (film_id,),
        )
        if cursor.rowcount == 0:
            return _error("Film bulunamadı.", 404)
        connection.commit()
        return "", 204

    return app
