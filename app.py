from threading import Lock

from flask import Flask, render_template, request

from database import initialize_database
from db_crud import add_device, delete_device, get_all_devices, get_device
from monitoring import monitor_all_devices, monitor_device
from validation import validate_ip_address

app = Flask(__name__)
app.json.sort_keys = False

monitoring_lock = Lock()


@app.route("/", methods=["GET"])
def get_homepage():
    return render_template("index.html")


def device_to_dict(device: tuple) -> dict[str, int | str | float | None]:
    return {
        "device_id": device[0],
        "device_name": device[1],
        "ip_address": device[2],
        "description": device[3],
        "status": device[4],
        "latency": device[5],
        "last_checked": device[6],
    }


@app.route("/api/devices", methods=["GET"])
def retrieve_devices():
    devices_tuple = get_all_devices()
    if devices_tuple is None:
        return {"error": "Unable to retrieve devices"}, 500
    devices_dict = []
    for device in devices_tuple:
        devices_dict.append(device_to_dict(device))

    return devices_dict, 200


@app.route("/api/devices/<int:device_id>", methods=["GET"])
def retrieve_device(device_id: int):
    response, device = get_device(device_id)
    if response == "not_found":
        return {"error": "Device not found"}, 404
    elif response == "error":
        return {"error": "Unable to retrieve"}, 500
    device = device_to_dict(device)

    return device, 200


@app.route("/api/devices", methods=["POST"])
def create_device():
    device = request.get_json(silent=True)
    if device is None:
        return {"error": "Invalid device data"}, 400

    if not isinstance(device, dict):
        return {"error": "Invalid device data"}, 400

    device_name = device.get("device_name")
    if device_name is None:
        return {"error": "Device name is required"}, 400

    if not isinstance(device_name, str):
        return {"error": "Device Name has to be a string"}, 400

    device_name = device_name.strip()
    if device_name == "":
        return {"error": "Device name is required"}, 400

    ip_address = device.get("ip_address")
    if ip_address is None:
        return {"error": "IP Address is required"}, 400

    if not isinstance(ip_address, str):
        return {"error": "Ip address has to be a string"}, 400

    ip_address = ip_address.strip()
    if ip_address == "":
        return {"error": "IP Address is required"}, 400

    if not validate_ip_address(ip_address):
        return {"error": "Invalid Ipv4 address"}, 400

    description = device.get("description")
    if description is not None:
        if not isinstance(description, str):
            return {"error": "Description has to be a string"}, 400

        description = description.strip()
        if description == "":
            description = None

    response = add_device(device_name, ip_address, description)

    if response == "created":
        return {"message": "Device was added successfully!"}, 201
    elif response == "duplicate":
        return {"error": "A device with this IP address already exists"}, 409
    else:
        return {"error": "Unable to add device"}, 500


@app.route("/api/devices/<int:device_id>", methods=["DELETE"])
def remove_device(device_id: int):
    response = delete_device(device_id)
    if response == "deleted":
        return {"message": "Device was deleted successfully"}, 200
    elif response == "not_found":
        return {"error": "Device not found"}, 404
    else:
        return {"error": "Unable to delete device"}, 500


@app.route("/api/devices/<int:device_id>/monitor", methods=["POST"])
def monitor_single_device(device_id: int):

    if not monitoring_lock.acquire(blocking=False):
        return {"error": "Monitoring is already in progress"}, 409

    try:
        response = monitor_device(device_id)

        if response == "success":
            return {"message": "Device monitoring completed successfully"}, 200
        elif response == "not_found":
            return {"error": "Device not found"}, 404
        else:
            return {"error": "Unable to monitor device"}, 500
    finally:
        monitoring_lock.release()


@app.route("/api/monitor", methods=["POST"])
def monitor_devices():

    if not monitoring_lock.acquire(blocking=False):
        return {"error": "Monitoring is already in progress"}, 409

    try:
        response = monitor_all_devices()
        if response is None:
            return {"error": "Unable to monitor devices"}, 500

        return response, 200
    finally:
        monitoring_lock.release()


if __name__ == "__main__":
    initialize_database()
    app.run(host="127.0.0.1", debug=False)
