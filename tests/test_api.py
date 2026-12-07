import pytest

import app as app_module
import db_crud
import monitoring
from app import monitoring_lock
from db_crud import add_device


def test_get_homepage(client):
    # Act
    response = client.get("/")
    body = response.get_data(as_text=True)

    # Assert
    assert response.status_code == 200
    assert "Network Monitoring Dashboard" in body


def test_get_devices_empty(client):
    # Act
    response = client.get("/api/devices")
    devices = response.get_json()

    # Assert
    assert response.status_code == 200
    assert devices == []


def test_get_devices_success(client):
    # Arrange
    device_name = "Router"
    ip_address = "192.168.1.1"
    description = "Main Router"

    add_device(device_name, ip_address, description)

    device_name = "Computer"
    ip_address = "192.168.1.10"

    add_device(device_name, ip_address)

    # Act
    response = client.get("/api/devices")
    devices = response.get_json()

    # Assert
    assert response.status_code == 200
    assert len(devices) == 2
    assert {device["device_name"]: device["ip_address"] for device in devices} == {
        "Router": "192.168.1.1",
        "Computer": "192.168.1.10",
    }


def test_get_device_success(client):
    # Arrange
    device_name = "Router"
    ip_address = "192.168.1.1"
    description = "Main Router"

    add_device(device_name, ip_address, description)

    # Act
    response = client.get("/api/devices/1")
    device = response.get_json()

    # Assert
    assert response.status_code == 200
    assert device["device_id"] == 1
    assert device["device_name"] == "Router"
    assert device["ip_address"] == "192.168.1.1"
    assert device["description"] == "Main Router"
    assert device["status"] == "Not Checked"
    assert device["latency"] is None
    assert device["last_checked"] is None


def test_get_device_not_found(client):
    # Act
    response = client.get("/api/devices/999")
    device = response.get_json()

    # Assert
    assert response.status_code == 404
    assert device == {"error": "Device not found"}


def test_create_device_success(client):
    device = {
        "device_name": "Router",
        "ip_address": "192.168.1.1",
        "description": "Main Router",
    }

    # Act
    result = client.post("/api/devices", json=device)
    message = result.get_json()

    response = client.get("/api/devices/1")
    device = response.get_json()

    # Assert
    assert result.status_code == 201
    assert message["message"] == "Device was added successfully!"
    assert response.status_code == 200
    assert device["device_name"] == "Router"
    assert device["ip_address"] == "192.168.1.1"
    assert device["description"] == "Main Router"


def test_create_device_duplicate_ip(client):
    # Arrange
    device_name = "Router"
    ip_address = "192.168.1.1"
    description = "Main Router"

    add_device(device_name, ip_address, description)

    device = {
        "device_name": "Computer",
        "ip_address": "192.168.1.1",
    }

    # Act
    result = client.post("/api/devices", json=device)
    message = result.get_json()

    response = client.get("/api/devices")
    devices = response.get_json()

    # Assert
    assert result.status_code == 409
    assert message == {"error": "A device with this IP address already exists"}
    assert response.status_code == 200
    assert len(devices) == 1


@pytest.mark.parametrize(
    "device_data",
    [
        {"ip_address": "192.168.1.1"},
        {"device_name": "", "ip_address": "192.168.1.1"},
        {"device_name": " ", "ip_address": "192.168.1.1"},
        {"device_name": "Router"},
        {"device_name": "Router", "ip_address": "999.999.999"},
        {"device_name": 12, "ip_address": "192.168.1.1"},
        {"device_name": "Router", "ip_address": 12},
        {"device_name": "Router", "ip_address": "192.168.1.1", "description": 12},
        {"device_name": "Router", "ip_address": ""},
        {"device_name": "Router", "ip_address": " "},
    ],
)
def test_create_device_invalid_data(client, device_data):
    # Act
    result = client.post("/api/devices", json=device_data)
    message = result.get_json()

    response = client.get("/api/devices")
    devices = response.get_json()

    # Assert
    assert result.status_code == 400
    assert "error" in message
    assert response.status_code == 200
    assert devices == []


def test_create_device_missing_body(client):
    # Act
    result = client.post("/api/devices")
    message = result.get_json()

    # Act
    assert result.status_code == 400
    assert message == {"error": "Invalid device data"}


def test_create_device_without_description(client):
    device = {"device_name": "Router", "ip_address": "192.168.1.1"}

    # Act
    result = client.post("/api/devices", json=device)

    response = client.get("/api/devices/1")
    device = response.get_json()

    # Assert
    assert result.status_code == 201
    assert response.status_code == 200
    assert device["description"] is None


def test_create_device_whitespace_normalization(client):
    device = {
        "device_name": " Router ",
        "ip_address": " 192.168.1.1 ",
        "description": " Main Router ",
    }

    # Act
    result = client.post("/api/devices", json=device)

    response = client.get("/api/devices/1")
    device = response.get_json()

    # Assert
    assert result.status_code == 201
    assert response.status_code == 200
    assert device["device_name"] == "Router"
    assert device["ip_address"] == "192.168.1.1"
    assert device["description"] == "Main Router"


def test_create_device_invalid_json_structure(client):
    # Act
    response = client.post("/api/devices", json=[])
    message = response.get_json()

    # Assert
    assert response.status_code == 400
    assert message == {"error": "Invalid device data"}


def test_delete_device_success(client):
    # Arrange
    device_name = "Router"
    ip_address = "192.168.1.1"
    description = "Main Router"

    add_device(device_name, ip_address, description)

    # Act
    result = client.delete("/api/devices/1")
    message = result.get_json()

    # Assert
    assert result.status_code == 200
    assert message == {"message": "Device was deleted successfully"}

    # Act
    response = client.get("/api/devices")
    devices = response.get_json()

    # Assert
    assert response.status_code == 200
    assert devices == []


def test_delete_device_not_found(client):
    # Act
    result = client.delete("/api/devices/999")
    message = result.get_json()

    # Assert
    assert result.status_code == 404
    assert message == {"error": "Device not found"}


def test_monitor_single_device_success(client, monkeypatch):
    # Arrange
    device_name = "Router"
    ip_address = "192.168.1.1"
    description = "Main Router"

    add_device(device_name, ip_address, description)

    monkeypatch.setattr(
        monitoring, "ping_device", lambda ip_address: ("Reachable", 15.5)
    )

    # Act
    result = client.post("/api/devices/1/monitor")
    message = result.get_json()

    # Assert
    assert result.status_code == 200
    assert message == {"message": "Device monitoring completed successfully"}

    # Act
    response = client.get("/api/devices/1")
    device = response.get_json()

    # Assert
    assert response.status_code == 200
    assert device["status"] == "Reachable"
    assert device["latency"] == 15.5
    assert device["last_checked"] is not None


def test_monitor_single_device_not_found(client):
    # Act
    result = client.post("/api/devices/999/monitor")
    message = result.get_json()

    # Assert
    assert result.status_code == 404
    assert message == {"error": "Device not found"}


def test_monitor_all_devices_success(client, monkeypatch):
    # Arrange
    device_name = "Router"
    ip_address = "192.168.1.1"
    description = "Main Router"

    add_device(device_name, ip_address, description)

    device_name = "Computer"
    ip_address = "192.168.1.10"

    add_device(device_name, ip_address)

    device_name = "Switch"
    ip_address = "192.168.1.20"

    add_device(device_name, ip_address)

    monkeypatch.setattr(
        monitoring, "ping_device", lambda ip_address: ("Reachable", 15.5)
    )

    # Act
    result = client.post("/api/monitor")
    devices = result.get_json()

    # Assert
    assert result.status_code == 200
    assert devices["total"] == 3
    assert devices["successful"] == 3
    assert devices["failed"] == 0


def test_monitor_all_devices_empty(client):
    # Act
    result = client.post("/api/monitor")
    devices = result.get_json()

    # Assert
    assert result.status_code == 200
    assert devices["total"] == 0
    assert devices["successful"] == 0
    assert devices["failed"] == 0


def test_monitor_all_devices_partial_failure(client, monkeypatch):
    # Arrange
    device_name = "Router"
    ip_address = "192.168.1.1"
    description = "Main Router"

    add_device(device_name, ip_address, description)

    device_name = "Computer"
    ip_address = "192.168.1.10"

    add_device(device_name, ip_address)

    device_name = "Switch"
    ip_address = "192.168.1.20"

    add_device(device_name, ip_address)

    def fake_ping(ip_address):
        if ip_address == "192.168.1.1":
            return ("Reachable", 15.5)
        elif ip_address == "192.168.1.10":
            return None
        elif ip_address == "192.168.1.20":
            return ("Unreachable", None)
        else:
            raise AssertionError(f"Unexpected IP address: {ip_address}")

    monkeypatch.setattr(monitoring, "ping_device", fake_ping)

    # Act
    result = client.post("/api/monitor")
    devices = result.get_json()

    # Assert
    assert result.status_code == 200
    assert devices["total"] == 3
    assert devices["successful"] == 2
    assert devices["failed"] == 1


def test_get_devices_database_failure(client, monkeypatch):
    # Arrange
    monkeypatch.setattr(db_crud, "get_connection", lambda: None)

    # Act
    result = client.get("/api/devices")
    message = result.get_json()

    # Assert
    assert result.status_code == 500
    assert message == {"error": "Unable to retrieve devices"}


def test_get_device_database_failure(client, monkeypatch):
    # Arrange
    monkeypatch.setattr(db_crud, "get_connection", lambda: None)

    # Act
    result = client.get("/api/devices/1")
    message = result.get_json()

    # Assert
    assert result.status_code == 500
    assert message == {"error": "Unable to retrieve"}


def test_create_device_database_failure(client, monkeypatch):
    # Arrange
    device = {
        "device_name": "Router",
        "ip_address": "192.168.1.1",
        "description": "Main Router",
    }

    monkeypatch.setattr(db_crud, "get_connection", lambda: None)

    # Act
    result = client.post("/api/devices", json=device)
    message = result.get_json()

    # Assert
    assert result.status_code == 500
    assert message == {"error": "Unable to add device"}


def test_delete_device_database_failure(client, monkeypatch):
    # Arrange
    monkeypatch.setattr(db_crud, "get_connection", lambda: None)

    # Act
    result = client.delete("/api/devices/1")
    message = result.get_json()

    # Assert
    assert result.status_code == 500
    assert message == {"error": "Unable to delete device"}


def test_monitor_all_devices_database_failure(client, monkeypatch):
    # Arrange
    monkeypatch.setattr(db_crud, "get_connection", lambda: None)

    # Act
    result = client.post("/api/monitor")
    message = result.get_json()

    # Assert
    assert result.status_code == 500
    assert message == {"error": "Unable to monitor devices"}


def test_monitor_single_device_network_failure(client, monkeypatch):
    # Arrange
    device_name = "Router"
    ip_address = "192.168.1.1"
    description = "Main Router"

    add_device(device_name, ip_address, description)

    monkeypatch.setattr(monitoring, "ping_device", lambda ip_address: None)

    # Act
    result = client.post("/api/devices/1/monitor")
    message = result.get_json()

    # Assert
    assert result.status_code == 500
    assert message == {"error": "Unable to monitor device"}

    # Act
    response = client.get("/api/devices/1")
    device = response.get_json()

    # Assert
    assert response.status_code == 200
    assert device["status"] == "Not Checked"
    assert device["latency"] is None
    assert device["last_checked"] is None


def test_monitor_single_device_database_failure(client, monkeypatch):
    # Arrange
    monkeypatch.setattr(db_crud, "get_connection", lambda: None)

    # Act
    result = client.post("/api/devices/1/monitor")
    message = result.get_json()

    # Assert
    assert result.status_code == 500
    assert message == {"error": "Unable to monitor device"}


def test_monitor_all_devices_complete_failure(client, monkeypatch):
    # Arrange
    device_name = "Router"
    ip_address = "192.168.1.1"
    description = "Main Router"

    add_device(device_name, ip_address, description)

    device_name = "Computer"
    ip_address = "192.168.1.10"

    add_device(device_name, ip_address)

    device_name = "Switch"
    ip_address = "192.168.1.20"

    add_device(device_name, ip_address)

    monkeypatch.setattr(monitoring, "ping_device", lambda ip_address: None)

    # Act
    result = client.post("/api/monitor")
    devices = result.get_json()

    # Assert
    assert result.status_code == 200
    assert devices["total"] == 3
    assert devices["successful"] == 0
    assert devices["failed"] == 3


def test_monitor_single_device_locked(client):
    # Arrange
    monitoring_lock.acquire()

    try:
        # Act
        result = client.post("/api/devices/1/monitor")
        message = result.get_json()

        # Assert
        assert result.status_code == 409
        assert message == {"error": "Monitoring is already in progress"}

    finally:
        if monitoring_lock.locked():
            monitoring_lock.release()


def test_monitor_all_devices_locked(client):
    # Arrange
    monitoring_lock.acquire()

    try:
        # Act
        result = client.post("/api/monitor")
        message = result.get_json()

        # Assert
        assert result.status_code == 409
        assert message == {"error": "Monitoring is already in progress"}

    finally:
        if monitoring_lock.locked():
            monitoring_lock.release()


def test_rejected_monitoring_request_preserves_lock(client):
    # Arrange
    monitoring_lock.acquire()

    try:
        # Act
        result = client.post("/api/monitor")

        # Assert
        assert result.status_code == 409
        assert monitoring_lock.locked() is True

        # Act
        response = client.post("/api/devices/1/monitor")

        # Assert
        assert response.status_code == 409
        assert monitoring_lock.locked() is True

    finally:
        if monitoring_lock.locked():
            monitoring_lock.release()

    assert monitoring_lock.locked() is False


def test_single_monitor_lock_recovery_after_failure(client, monkeypatch):
    # Arrange
    device_name = "Router"
    ip_address = "192.168.1.1"
    description = "Main Router"

    add_device(device_name, ip_address, description)

    monkeypatch.setattr(monitoring, "ping_device", lambda ip_address: None)

    # Act
    result = client.post("/api/devices/1/monitor")

    # Assert
    assert result.status_code == 500
    assert monitoring_lock.locked() is False

    # Arrange
    monkeypatch.setattr(
        monitoring, "ping_device", lambda ip_address: ("Reachable", 15.5)
    )

    # Act
    result = client.post("/api/devices/1/monitor")

    # Assert
    assert result.status_code == 200
    assert monitoring_lock.locked() is False


def test_bulk_monitor_lock_recovery_after_failure(client, monkeypatch):
    # Arrange
    original_connection = db_crud.get_connection

    monkeypatch.setattr(db_crud, "get_connection", lambda: None)

    # Act
    result = client.post("/api/monitor")

    # Assert
    assert result.status_code == 500
    assert monitoring_lock.locked() is False

    # Arrange
    monkeypatch.setattr(db_crud, "get_connection", original_connection)

    # Act
    result = client.post("/api/monitor")

    # Assert
    assert result.status_code == 200
    assert monitoring_lock.locked() is False


def test_single_monitor_lock_recovery_after_exception(client, monkeypatch):
    # Arrange
    def fake_monitor(device_id):
        raise RuntimeError("Simulated unexpected error")

    monkeypatch.setattr(app_module, "monitor_device", fake_monitor)

    # Act
    with pytest.raises(RuntimeError, match="Simulated unexpected error"):
        client.post("/api/devices/1/monitor")

    # Assert
    assert monitoring_lock.locked() is False


def test_bulk_monitor_lock_recovery_after_exception(client, monkeypatch):
    # Arrange
    def fake_monitor():
        raise RuntimeError("Simulated unexpected error")

    monkeypatch.setattr(app_module, "monitor_all_devices", fake_monitor)

    # Act
    with pytest.raises(RuntimeError, match="Simulated unexpected error"):
        client.post("/api/monitor")

    # Assert
    assert monitoring_lock.locked() is False
