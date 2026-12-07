import db_crud
from db_crud import (
    add_device,
    delete_device,
    get_all_devices,
    get_device,
    update_device_status,
)


def test_add_device_success(test_database):
    # Arrange
    device_name = "Router"
    ip_address = "192.168.1.1"
    description = "Main Router"

    # Act
    result = add_device(device_name, ip_address, description)

    # Assert
    assert result == "created"


def test_add_device_duplicate_ip(test_database):
    # Arrange
    device_name = "Router"
    ip_address = "192.168.1.1"

    add_device(device_name, ip_address)

    # Act
    result = add_device("Computer", ip_address)
    devices = get_all_devices()

    # Assert
    assert result == "duplicate"
    assert len(devices) == 1


def test_add_device_without_description(test_database):
    # Arrange
    device_name = "Computer"
    ip_address = "192.168.1.10"

    # Act
    result = add_device(device_name, ip_address)
    response, device = get_device(1)

    # Assert
    assert response == "success"
    assert device is not None
    assert result == "created"
    assert device[3] is None


def test_add_device_default_values(test_database):
    # Arrange
    device_name = "Router"
    ip_address = "192.168.1.1"
    description = "Main Router"

    add_device(device_name, ip_address, description)

    # Act
    response, device = get_device(1)

    # Assert
    assert response == "success"
    assert device is not None
    assert device[4] == "Not Checked"
    assert device[5] is None
    assert device[6] is None


def test_get_all_devices_success(test_database):
    # Arrange
    device_name = "Router"
    ip_address = "192.168.1.1"
    description = "Main Router"

    add_device(device_name, ip_address, description)

    device_name = "Computer"
    ip_address = "192.168.1.10"

    add_device(device_name, ip_address)

    # Act
    devices = get_all_devices()

    # Assert
    assert devices is not None
    assert len(devices) == 2


def test_get_all_devices_empty(test_database):
    # Act
    devices = get_all_devices()

    # Assert
    assert devices == []


def test_get_device_success(test_database):
    # Arrange
    device_name = "Router"
    ip_address = "192.168.1.1"
    description = "Main Router"

    add_device(device_name, ip_address, description)

    # Act
    response, device = get_device(1)

    # Assert
    assert response == "success"
    assert device is not None
    assert device[1] == device_name
    assert device[2] == ip_address
    assert device[3] == description


def test_get_device_not_found(test_database):
    # Act
    response, device = get_device(999)

    # Assert
    assert response == "not_found"
    assert device is None


def test_delete_device_success(test_database):
    # Arrange
    device_name = "Router"
    ip_address = "192.168.1.1"
    description = "Main Router"

    add_device(device_name, ip_address, description)

    # Act
    result = delete_device(1)
    response, device = get_device(1)

    # Assert
    assert result == "deleted"
    assert response == "not_found"
    assert device is None


def test_delete_device_not_found(test_database):
    # Assert
    result = delete_device(999)

    # Act
    assert result == "not_found"


def test_delete_device_preserves_other_devices(test_database):
    # Arrange
    device_name = "Router"
    ip_address = "192.168.1.1"
    description = "Main Router"

    add_device(device_name, ip_address, description)

    device_name = "Computer"
    ip_address = "192.168.1.10"

    add_device(device_name, ip_address)

    # Act
    result = delete_device(1)
    devices = get_all_devices()

    # Assert
    assert result == "deleted"
    assert devices is not None
    assert len(devices) == 1
    assert devices[0][1] == device_name
    assert devices[0][2] == ip_address


def test_update_device_status_reachable(test_database):
    # Arrange
    device_name = "Router"
    ip_address = "192.168.1.1"
    description = "Main Router"

    add_device(device_name, ip_address, description)

    status = "Reachable"
    latency = 15.5
    last_checked = "2026-12-05T19:00:00+00:00"

    # Act
    result = update_device_status(1, status, latency, last_checked)
    response, device = get_device(1)

    # Assert
    assert result == "success"
    assert response == "success"
    assert device is not None
    assert device[4] == status
    assert device[5] == latency
    assert device[6] == last_checked


def test_update_device_status_unreachable(test_database):
    # Arrange
    device_name = "Router"
    ip_address = "192.168.1.1"
    description = "Main Router"

    add_device(device_name, ip_address, description)

    status = "Unreachable"
    latency = None
    last_checked = "2026-12-05T19:00:00+00:00"

    # Act
    result = update_device_status(1, status, latency, last_checked)
    response, device = get_device(1)

    # Assert
    assert result == "success"
    assert response == "success"
    assert device is not None
    assert device[4] == status
    assert device[5] is None
    assert device[6] == last_checked


def test_update_device_status_not_found(test_database):
    # Arrange
    status = "Reachable"
    latency = 15.5
    last_checked = "2026-12-05T19:00:00+00:00"

    # Act
    result = update_device_status(999, status, latency, last_checked)

    # Assert
    assert result == "not_found"


def test_update_device_status_negative_latency(test_database):
    # Arrange
    device_name = "Router"
    ip_address = "192.168.1.1"
    description = "Main Router"

    add_device(device_name, ip_address, description)

    status = "Reachable"
    latency = -10.0
    last_checked = "2026-12-05T19:00:00+00:00"

    # Act
    result = update_device_status(1, status, latency, last_checked)
    response, device = get_device(1)

    # Assert
    assert result == "error"
    assert response == "success"
    assert device is not None
    assert device[4] == "Not Checked"
    assert device[5] is None
    assert device[6] is None


def test_add_device_connection_failure(test_database, monkeypatch):
    # Arrange
    device_name = "Router"
    ip_address = "192.168.1.1"
    description = "Main Router"

    monkeypatch.setattr(db_crud, "get_connection", lambda: None)

    # Act
    result = add_device(device_name, ip_address, description)

    # Assert
    assert result == "error"


def test_get_all_devices_connection_failure(test_database, monkeypatch):
    # Arrange
    device_name = "Router"
    ip_address = "192.168.1.1"
    description = "Main Router"

    add_device(device_name, ip_address, description)

    monkeypatch.setattr(db_crud, "get_connection", lambda: None)

    # Act
    result = get_all_devices()

    # Assert
    assert result is None


def test_get_device_connection_failure(test_database, monkeypatch):
    # Arrange
    device_name = "Router"
    ip_address = "192.168.1.1"
    description = "Main Router"

    add_device(device_name, ip_address, description)

    monkeypatch.setattr(db_crud, "get_connection", lambda: None)

    # Act
    response, device = get_device(1)

    # Assert
    assert response == "error"
    assert device is None


def test_delete_device_connection_failure(test_database, monkeypatch):
    # Arrange
    device_name = "Router"
    ip_address = "192.168.1.1"
    description = "Main Router"

    add_device(device_name, ip_address, description)

    monkeypatch.setattr(db_crud, "get_connection", lambda: None)

    # Act
    result = delete_device(1)

    # Assert
    assert result == "error"


def test_update_device_status_connection_failure(test_database, monkeypatch):
    # Arrange
    device_name = "Router"
    ip_address = "192.168.1.1"
    description = "Main Router"

    add_device(device_name, ip_address, description)

    monkeypatch.setattr(db_crud, "get_connection", lambda: None)

    status = "Reachable"
    latency = 15.5
    last_checked = "2026-12-05T19:00:00+00:00"

    # Act
    result = update_device_status(1, status, latency, last_checked)

    # Assert
    assert result == "error"
