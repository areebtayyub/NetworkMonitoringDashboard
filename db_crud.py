import sqlite3
from sqlite3 import Error, IntegrityError

from database import get_connection


def add_device(
    device_name: str, ip_address: str, description: str | None = None
) -> str:
    con = get_connection()
    if con is None:
        return "error"

    try:
        cur = con.cursor()

        cur.execute(
            """
            INSERT INTO devices(
            device_name,
            ip_address,
            description) 
            VALUES (?, ?, ?)
        """,
            (device_name, ip_address, description),
        )

        con.commit()
        return "created"
    except IntegrityError as e:
        if e.sqlite_errorcode == sqlite3.SQLITE_CONSTRAINT_UNIQUE:
            print(f"Duplicate IP address: {ip_address}")
            return "duplicate"
        else:
            print(f"Integrity error occurred: {e}")
            return "error"
    except Error as e:
        print(f"Unable to insert device: {e}")
        return "error"
    finally:
        con.close()


def get_all_devices() -> list[tuple] | None:
    con = get_connection()
    if con is None:
        return None

    try:
        cur = con.cursor()
        cur.execute("SELECT * FROM devices")
        devices: list[tuple] = cur.fetchall()
        return devices

    except Error as e:
        print(f"Unable to get all devices: {e}")
        return None
    finally:
        con.close()


def get_device(device_id: int) -> tuple[str, tuple | None]:
    con = get_connection()
    if con is None:
        return ("error", None)

    try:
        cur = con.cursor()
        cur.execute("SELECT * FROM devices WHERE device_id = ?", (device_id,))
        device = cur.fetchone()
        if device is None:
            return ("not_found", None)
        return ("success", device)

    except Error as e:
        print(f"Unable to get device: {e}")
        return ("error", None)
    finally:
        con.close()


def delete_device(device_id: int) -> str:
    con = get_connection()
    if con is None:
        return "error"

    try:
        cur = con.cursor()
        cur.execute("DELETE FROM devices WHERE device_id = ?", (device_id,))
        if cur.rowcount == 1:
            con.commit()
            return "deleted"
        else:
            return "not_found"

    except Error as e:
        print(f"Unable to delete device: {e}")
        return "error"
    finally:
        con.close()


def update_device_status(
    device_id: int, status: str, latency: float | None, last_checked: str
) -> str:
    con = get_connection()
    if con is None:
        return "error"

    try:
        cur = con.cursor()
        cur.execute(
            """
        UPDATE devices 
        SET status = ?, latency = ?, last_checked = ?
        WHERE device_id = ?
        """,
            (status, latency, last_checked, device_id),
        )
        if cur.rowcount == 1:
            con.commit()
            return "success"
        else:
            return "not_found"
    except Error as e:
        print(f"Unable to update status: {e}")
        return "error"
    finally:
        con.close()
