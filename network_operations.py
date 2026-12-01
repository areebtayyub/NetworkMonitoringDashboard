from icmplib import ICMPLibError, ping

from validation import validate_ip_address


def ping_device(ip_address: str) -> tuple[str, float | None] | None:
    if not validate_ip_address(ip_address):
        return None
    try:
        host = ping(address=ip_address, count=3, timeout=2.0)
        if host.is_alive:
            return ("Reachable", host.avg_rtt)
        else:
            return ("Unreachable", None)

    except ICMPLibError as e:
        print(f"There was an error: {e}")
        return None
