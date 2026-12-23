from app import create_app


def _client(tmp_path):
    app = create_app(tmp_path / "filmler.sqlite3")
    app.config["TESTING"] = True
    return app.test_client()


def _post_film(client, baslik="Örnek Film", yonetmen="Örnek Yönetmen"):
    return client.post(
        "/api/filmler",
        json={"baslik": baslik, "yonetmen": yonetmen},
    )


def test_t1_empty_list(tmp_path):
    response = _client(tmp_path).get("/api/filmler")

    assert response.status_code == 200
    assert response.get_json() == []


def test_t2_valid_post_returns_id_and_record(tmp_path):
    response = _post_film(_client(tmp_path), "Başlangıç", "Christopher Nolan")

    assert response.status_code == 201
    film = response.get_json()
    assert film["id"] > 0
    assert film["baslik"] == "Başlangıç"
    assert film["yonetmen"] == "Christopher Nolan"


def test_t3_post_without_title_returns_400(tmp_path):
    response = _client(tmp_path).post(
        "/api/filmler",
        json={"yonetmen": "Örnek Yönetmen"},
    )

    assert response.status_code == 400


def test_t4_missing_film_returns_404(tmp_path):
    response = _client(tmp_path).get("/api/filmler/9999")

    assert response.status_code == 404


def test_t5_put_changes_director_and_get_confirms(tmp_path):
    client = _client(tmp_path)
    created = _post_film(client)
    film_id = created.get_json()["id"]

    updated = client.put(
        f"/api/filmler/{film_id}",
        json={"baslik": "Örnek Film", "yonetmen": "Yeni Yönetmen"},
    )
    fetched = client.get(f"/api/filmler/{film_id}")

    assert updated.status_code == 200
    assert fetched.status_code == 200
    assert fetched.get_json()["yonetmen"] == "Yeni Yönetmen"


def test_t6_delete_returns_204_then_get_returns_404(tmp_path):
    client = _client(tmp_path)
    film_id = _post_film(client).get_json()["id"]

    deleted = client.delete(f"/api/filmler/{film_id}")
    fetched = client.get(f"/api/filmler/{film_id}")

    assert deleted.status_code == 204
    assert fetched.status_code == 404


def test_t7_mixed_case_search_returns_only_matches(tmp_path):
    client = _client(tmp_path)
    _post_film(client, "İstanbul'da Bahar", "Yönetmen A")
    _post_film(client, "Ankara'da Sonbahar", "Yönetmen B")

    response = client.get("/api/filmler?q=iStaNbUl")

    assert response.status_code == 200
    films = response.get_json()
    assert len(films) == 1
    assert films[0]["baslik"] == "İstanbul'da Bahar"


def test_t8_recreated_app_preserves_database_records(tmp_path):
    database_path = tmp_path / "filmler.sqlite3"
    first_client = create_app(database_path).test_client()
    created = _post_film(first_client, "Kalıcı Film", "Yönetmen")

    second_client = create_app(database_path).test_client()
    response = second_client.get("/api/filmler")

    assert created.status_code == 201
    assert response.status_code == 200
    assert response.get_json()[0]["baslik"] == "Kalıcı Film"


def test_t9_malformed_json_returns_400(tmp_path):
    response = _client(tmp_path).post(
        "/api/filmler",
        data='{"baslik":',
        content_type="application/json",
    )

    assert response.status_code == 400


def test_t10_root_shows_api_name_and_endpoint_list(tmp_path):
    response = _client(tmp_path).get("/")

    assert response.status_code == 200
    body = response.get_json()
    assert body["api"] == "Film Arşivi API"
    assert isinstance(body["endpointler"], list)
    assert {"method": "GET", "path": "/api/filmler"} in body["endpointler"]
