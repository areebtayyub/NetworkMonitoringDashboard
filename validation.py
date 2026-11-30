import ipaddress

def validate_ip_address(ip_address : str) -> bool:
    try:
        ipaddress.IPv4Address(ip_address)
        return True
    except ValueError as e:
        print(f"Invalid IP: {e}")
        return False

if __name__ == "__main__":
    print(validate_ip_address("192.168.1.1"))
    print(validate_ip_address("127.0.0.1"))
    print(validate_ip_address("8.8.8.8"))
    print(validate_ip_address("999.999.999.999"))
    print(validate_ip_address("192.168.1"))
    print(validate_ip_address("192.168.1.256"))
    print(validate_ip_address(""))
    print(validate_ip_address("google.com"))
    print(validate_ip_address("::1"))
    print(validate_ip_address("2001:db8::1"))
    print(validate_ip_address("192.168.1.-1"))
    print(validate_ip_address("192.168.1.1.5"))
