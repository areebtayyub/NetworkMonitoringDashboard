from db_crud import get_device, update_device_status,get_all_devices
from network_operations import ping_device
from datetime import datetime, timezone

def monitor_device(device_id : int) -> bool:
    device = get_device(device_id)
    if device is None:
        return False 

    ping = ping_device(device[2])

    if ping is None:
        return False 
    status, latency = ping
    current_datetime = datetime.now(timezone.utc).isoformat()
    return update_device_status(device_id,status,latency,current_datetime)

def monitor_all_devices() -> dict[str, int] | None:
    devices = get_all_devices()
    if devices is None:
        return None

    total = len(devices)
    successful = 0
    failed = 0

    for device in devices:
        monitor = monitor_device(device[0])
        if monitor:
            successful += 1
        else:
            failed +=1
        

    return {"total": total, "successful" : successful, "failed" : failed}
