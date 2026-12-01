from datetime import UTC, datetime

from db_crud import get_all_devices, get_device, update_device_status
from network_operations import ping_device


def monitor_device(device_id: int) -> str:
    response, device = get_device(device_id)
    if response != "success":
        return response

    ping = ping_device(device[2])

    if ping is None:
        return "error"
    status, latency = ping
    current_datetime = datetime.now(UTC).isoformat()
    return update_device_status(device_id, status, latency, current_datetime)


def monitor_all_devices() -> dict[str, int] | None:
    devices = get_all_devices()
    if devices is None:
        return None

    total = len(devices)
    successful = 0
    failed = 0

    for device in devices:
        monitor = monitor_device(device[0])
        if monitor == "success":
            successful += 1
        else:
            failed += 1

    return {"total": total, "successful": successful, "failed": failed}
