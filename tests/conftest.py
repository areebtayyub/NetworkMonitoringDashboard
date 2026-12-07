import pytest

import database
from app import app


@pytest.fixture
def test_database(tmp_path, monkeypatch):

    temporary_database_path = tmp_path / "test_database.db"
    monkeypatch.setattr(database, "DATABASE_PATH", temporary_database_path)
    database.initialize_database()
    return temporary_database_path


@pytest.fixture
def client(test_database, monkeypatch):
    monkeypatch.setitem(app.config, "TESTING", True)
    return app.test_client()
