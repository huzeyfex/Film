import pytest

from app import create_app


@pytest.fixture
def client(tmp_path):
    app = create_app(tmp_path / "test.sqlite3")
    app.config["TESTING"] = True
    return app.test_client()


def assert_error(response, status):
    assert response.status_code == status
    assert response.is_json
    body = response.get_json()
    assert set(body) == {"hata"}
    assert isinstance(body["hata"], str)
    assert body["hata"]


@pytest.mark.parametrize(
    "payload",
    [
        {},
        {"yonetmen": "Yönetmen"},
        {"baslik": "Film"},
        {"baslik": 1, "yonetmen": "Yönetmen"},
        {"baslik": "   ", "yonetmen": "Yönetmen"},
        {"baslik": "Film", "yonetmen": False},
        {"baslik": "Film", "yonetmen": "   "},
        {"baslik": "x" * 201, "yonetmen": "Yönetmen"},
        {"baslik": "Film", "yonetmen": "Yönetmen", "yapim_yili": True},
        {"baslik": "Film", "yonetmen": "Yönetmen", "yapim_yili": False},
        {"baslik": "Film", "yonetmen": "Yönetmen", "yapim_yili": 2020.5},
        {"baslik": "Film", "yonetmen": "Yönetmen", "yapim_yili": 1887},
        {"baslik": "Film", "yonetmen": "Yönetmen", "yapim_yili": 9999},
    ],
)
def test_post_rejects_invalid_film_data(client, payload):
    assert_error(client.post("/api/filmler", json=payload), 400)


@pytest.mark.parametrize(
    ("data", "content_type"),
    [
        ('{"baslik":', "application/json"),
        ("[]", "application/json"),
    ],
)
def test_post_rejects_malformed_or_non_object_json(client, data, content_type):
    response = client.post(
        "/api/filmler",
        data=data,
        content_type=content_type,
    )
    assert_error(response, 400)


def test_put_uses_the_same_validation(client):
    response = client.put(
        "/api/filmler/1",
        json={"baslik": "Film", "yonetmen": "Yönetmen", "yapim_yili": True},
    )
    assert_error(response, 400)


@pytest.mark.parametrize(
    ("path", "method", "status"),
    [
        ("/olmayan", "get", 404),
        ("/api/filmler", "put", 405),
        ("/api/filmler/999", "get", 404),
    ],
)
def test_http_errors_are_json(client, path, method, status):
    assert_error(getattr(client, method)(path), status)


def test_unexpected_errors_are_json(client):
    app = client.application

    @app.get("/test-error")
    def fail():
        raise RuntimeError("internal detail")

    assert_error(client.get("/test-error"), 500)
