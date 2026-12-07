import pytest

from validation import validate_ip_address


@pytest.mark.parametrize(
    "ip_address", ["192.168.1.1", "127.0.0.1", "8.8.8.8", "0.0.0.0", "255.255.255.255"]
)
def test_valid_ip_address(ip_address):
    # Act
    result = validate_ip_address(ip_address)
    # Assert
    assert result is True


@pytest.mark.parametrize(
    "ip_address",
    [
        "999.999.999.999",
        "192.168.1",
        "192.168.1.256",
        "",
        "google.com",
        "::1",
        "2001:db8::1",
        "192.168.1.-1",
        "192.168.1.1.5",
        " ",
    ],
)
def test_invalid_ip_address(ip_address):
    # Act
    result = validate_ip_address(ip_address)

    # Assert
    assert result is False
