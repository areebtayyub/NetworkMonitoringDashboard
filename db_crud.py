from database import get_connection
from sqlite3 import Error, IntegrityError


def add_device(device_name : str , ip_address : str, description : str | None = None) -> bool:
    con = get_connection()
    if con is None:
        return False
    
    try:
        cur = con.cursor()

        cur.execute("""
            INSERT INTO devices(
            device_name,
            ip_address,
            description) 
            VALUES (?, ?, ?)
        """, (device_name,ip_address,description))

        con.commit()
        return True
    except IntegrityError as e:
        print(f"Integrity error occurred: {e}")
        return False
    except Error as e:
        print(f"Unable to insert device: {e}")
        return False
    finally:
        con.close()

def get_all_devices() -> list[tuple] | None:
    con = get_connection()
    if con is None:
        return None

    try:
        cur = con.cursor()
        cur.execute("SELECT * FROM devices")
        devices : list[tuple] = cur.fetchall()
        return devices
    
    except Error as e:
        print(f"Unable to get all devices: {e}")
        return None
    finally:
        con.close()

def get_device(device_id : int) -> tuple | None:
    con = get_connection()
    if con is None:
        return None

    try:
        cur = con.cursor()
        cur.execute("SELECT * FROM devices WHERE device_id = ?", (device_id,))
        device = cur.fetchone()
        return device
    
    except Error as e:
        print(f"Unable to get device: {e}")
        return None
    finally:
        con.close()

def delete_device(device_id : int) -> bool:
    con = get_connection()
    if con is None:
        return False

    try:
        cur = con.cursor()
        cur.execute("DELETE FROM devices WHERE device_id = ?", (device_id,))
        if cur.rowcount == 1:
            con.commit()
            return True
        else:
            return False
        
        
    except Error as e:
        print(f"Unable to delete device: {e}")
        return False
    finally:
        con.close()


def update_device_status(device_id : int, status : str, latency : float | None, last_checked : str) -> bool:
    con = get_connection()
    if con is None:
        return False

    try:
        cur = con.cursor()
        cur.execute("""
        UPDATE devices 
        SET status = ?, latency = ?, last_checked = ?
        WHERE device_id = ?
        """,(status, latency, last_checked, device_id))
        if cur.rowcount == 1:
            con.commit()
            return True
        else:
            return False
    except Error as e:
        print(f"Unable to update status: {e}")
        return False
    finally:
        con.close()


