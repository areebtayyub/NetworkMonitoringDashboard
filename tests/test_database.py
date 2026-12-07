import database
from db_crud import get_all_devices


def test_database_exists(test_database):
    assert test_database.exists()


def test_database_path(test_database):
    assert database.DATABASE_PATH == test_database


def test_database_connection(test_database):
    # Act
    con = database.get_connection()

    # Assert
    assert con is not None

    # Cleanup
    con.close()


def test_database_empty(test_database):
    # Act
    devices = get_all_devices()

    # Assert
    assert devices == []
