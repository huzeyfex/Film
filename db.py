import os
import sqlite3
from contextlib import closing
from pathlib import Path

from flask import current_app, g


SCHEMA_PATH = Path(__file__).with_name("schema.sql")


def _connect(database):
    database = os.fspath(database)
    if database != ":memory:":
        Path(database).parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(database)
    connection.row_factory = sqlite3.Row
    return connection


def get_db():
    if "db" not in g:
        g.db = _connect(current_app.config["DATABASE"])
    return g.db


def close_db(error=None):
    connection = g.pop("db", None)
    if connection is not None:
        connection.close()


def init_db():
    schema = SCHEMA_PATH.read_text(encoding="utf-8")
    with closing(_connect(current_app.config["DATABASE"])) as connection:
        connection.executescript(schema)


def init_app(app):
    app.config.setdefault(
        "DATABASE",
        str(Path(app.instance_path) / "film.sqlite3"),
    )
    app.teardown_appcontext(close_db)

    with app.app_context():
        init_db()
