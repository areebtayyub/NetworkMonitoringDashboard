from icmplib import ping, ICMPLibError
from validation import validate_ip_address

def ping_device(ip_address : str) -> tuple[str, float | None] | None:
    if not validate_ip_address(ip_address):
        return None
    try:
        host = ping(address=ip_address,count=3,timeout=2.0)
        if host.is_alive:
            return ("Reachable",host.avg_rtt)
        else:
            return ("Unreachable",None)

    except ICMPLibError as e:
        print(f"There was an error: {e}")
        return None

if __name__ == "__main__":
    print(ping_device("127.0.0.1"))
    print(ping_device("8.8.8.8"))
    print(ping_device("192.0.2.1"))
    print(ping_device("999.999.999.999"))
