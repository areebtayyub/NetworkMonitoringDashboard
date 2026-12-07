from datetime import datetime

import monitoring
from db_crud import add_device, get_device
from monitoring import monitor_all_devices, monitor_device


def test_monitor_device_reachable(test_database, monkeypatch):
    # Arrange
    device_name = "Router"
    ip_address = "192.168.1.1"
    description = "Main Router"

    add_device(device_name, ip_address, description)

    monkeypatch.setattr(
        monitoring, "ping_device", lambda ip_address: ("Reachable", 15.5)
    )

    # Act
    result = monitor_device(1)
    response, device = get_device(1)

    # Assert
    assert result == "success"
    assert response == "success"
    assert device is not None
    assert device[4] == "Reachable"
    assert device[5] == 15.5
    assert device[6] is not None
    datetime.fromisoformat(device[6])


def test_monitor_device_unreachable(test_database, monkeypatch):
    # Arrange
    device_name = "Router"
    ip_address = "192.168.1.10"
    description = "Main Router"

    add_device(device_name, ip_address, description)

    monkeypatch.setattr(
        monitoring, "ping_device", lambda ip_address: ("Unreachable", None)
    )

    # Act
    result = monitor_device(1)
    response, device = get_device(1)

    # Assert
    assert result == "success"
    assert response == "success"
    assert device is not None
    assert device[4] == "Unreachable"
    assert device[5] is None
    assert device[6] is not None
    datetime.fromisoformat(device[6])


def test_monitor_device_not_found(test_database, monkeypatch):

    def unexpected_ping(ip_address):
        raise AssertionError("Ping should not be called")

    monkeypatch.setattr(monitoring, "ping_device", unexpected_ping)

    # Act
    result = monitor_device(1)

    # Assert
    assert result == "not_found"


def test_monitor_device_ping_failure(test_database, monkeypatch):
    # Arrange
    device_name = "Router"
    ip_address = "192.168.1.10"
    description = "Main Router"

    add_device(device_name, ip_address, description)

    monkeypatch.setattr(monitoring, "ping_device", lambda ip_address: None)

    # Act
    result = monitor_device(1)
    response, device = get_device(1)

    # Assert
    assert result == "error"
    assert response == "success"
    assert device is not None
    assert device[4] == "Not Checked"
    assert device[5] is None
    assert device[6] is None


def test_monitor_device_database_failure(test_database, monkeypatch):
    # Arrange
    monkeypatch.setattr(monitoring, "get_device", lambda device_id: ("error", None))

    def unexpected_ping(ip_address):
        raise AssertionError("Ping should not be called")

    monkeypatch.setattr(monitoring, "ping_device", unexpected_ping)

    # Act
    result = monitor_device(1)

    # Assert
    assert result == "error"


def test_monitor_all_devices_success(test_database, monkeypatch):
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
    devices = monitor_all_devices()

    # Assert
    assert devices["total"] == 3
    assert devices["successful"] == 3
    assert devices["failed"] == 0


def test_monitor_all_devices_empty(test_database, monkeypatch):
    # Arrange
    def unexpected_ping(ip_address):
        raise AssertionError("Ping should not be called")

    monkeypatch.setattr(monitoring, "ping_device", unexpected_ping)

    # Act
    devices = monitor_all_devices()

    # Assert
    assert devices["total"] == 0
    assert devices["successful"] == 0
    assert devices["failed"] == 0


def test_monitor_all_devices_database_failure(test_database, monkeypatch):
    # Arrange
    monkeypatch.setattr(monitoring, "get_all_devices", lambda: None)

    def unexpected_ping(ip_address):
        raise AssertionError("Ping should not be called")

    monkeypatch.setattr(monitoring, "ping_device", unexpected_ping)

    # Act
    result = monitor_all_devices()

    # Assert
    assert result is None


def test_monitor_all_devices_partial_failure(test_database, monkeypatch):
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
    devices = monitor_all_devices()
    router_response, router = get_device(1)
    computer_response, computer = get_device(2)
    swtich_response, switch = get_device(3)

    # Assert
    assert devices["total"] == 3
    assert devices["successful"] == 2
    assert devices["failed"] == 1

    assert router_response == "success"
    assert swtich_response == "success"
    assert computer_response == "success"

    assert router is not None
    assert computer is not None
    assert switch is not None

    assert router[4] == "Reachable"
    assert computer[4] == "Not Checked"
    assert switch[4] == "Unreachable"
