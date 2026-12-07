from types import SimpleNamespace

from icmplib import ICMPLibError

import network_operations
from network_operations import ping_device


def test_ping_device_reachable(monkeypatch):
    # Arrange
    ip_address = "192.168.1.1"

    fake_host = SimpleNamespace(is_alive=True, avg_rtt=15.5)

    monkeypatch.setattr(network_operations, "ping", lambda **kwargs: fake_host)

    # Act
    device = ping_device(ip_address)

    # Assert
    assert device == ("Reachable", 15.5)


def test_ping_device_unreachable(monkeypatch):
    # Arrange
    ip_address = "192.168.1.10"

    fake_host = SimpleNamespace(is_alive=False, avg_rtt=None)

    monkeypatch.setattr(network_operations, "ping", lambda **kwargs: fake_host)

    # Act
    device = ping_device(ip_address)

    # Assert
    assert device == ("Unreachable", None)


def test_ping_device_invalid_ip(monkeypatch):
    # Arrange
    ip_address = "999.999.999.999"

    def unexpected_ping(**kwargs):
        raise AssertionError("Ping should not be called for an invalid IP")

    monkeypatch.setattr(network_operations, "ping", unexpected_ping)

    # Act
    device = ping_device(ip_address)

    # Assert
    assert device is None


def test_ping_device_exception(monkeypatch):
    # Arrange
    ip_address = "192.168.1.1"

    def fake_ping(**kwargs):
        raise ICMPLibError("Simulated network failed")

    monkeypatch.setattr(network_operations, "ping", fake_ping)

    # Act
    device = ping_device(ip_address)

    # Assert
    assert device is None
