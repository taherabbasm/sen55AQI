import os, time
from datetime import datetime
from dotenv import load_dotenv
from sensirion_i2c_driver import LinuxI2cTransceiver, I2cConnection
from sensirion_i2c_sen5x import Sen5xI2cDevice
from appwrite.client import Client
from appwrite.services.databases import Databases
from appwrite.exception import AppwriteException

load_dotenv()
APPWRITE_ENDPOINT = os.getenv("APPWRITE_ENDPOINT")
APPWRITE_PROJECT_ID = os.getenv("APPWRITE_PROJECT_ID")
APPWRITE_API_KEY = os.getenv("APPWRITE_API_KEY")
APPWRITE_DATABASE_ID = os.getenv("APPWRITE_DATABASE_ID")
APPWRITE_COLLECTION_ID = os.getenv("APPWRITE_COLLECTION_ID")
INTERVAL = int(os.getenv("MEASUREMENT_INTERVAL_SEC", "30"))
DEVICE = os.uname().nodename

client = Client()
client.set_endpoint(APPWRITE_ENDPOINT)
client.set_project(APPWRITE_PROJECT_ID)
client.set_key(APPWRITE_API_KEY)
db = Databases(client)

def now_iso():
    return datetime.now().astimezone().isoformat(timespec="seconds")

def upload(payload):
    for i in range(3):
        try:
            db.create_document(
                database_id=APPWRITE_DATABASE_ID,
                collection_id=APPWRITE_COLLECTION_ID,
                document_id="unique()",
                data=payload,
            )
            return True
        except AppwriteException as e:
            print("[Upload error]", e)
            time.sleep(2)
    return False

with LinuxI2cTransceiver("/dev/i2c-1") as i2c:
    dev = Sen5xI2cDevice(I2cConnection(i2c))
    dev.device_reset()
    time.sleep(0.2)
    dev.start_measurement()
    print("[OK] Started logging to Appwrite…")
    while True:
        m = dev.read_measured_values()
        data = {
            "timestamp": now_iso(),
            "device": DEVICE,
            "pm1_0": m.mass_concentration_pm1p0,
            "pm2_5": m.mass_concentration_pm2p5,
            "pm4_0": m.mass_concentration_pm4p0,
            "pm10_0": m.mass_concentration_pm10p0,
            "voc_index": m.voc_index,
            "nox_index": m.nox_index,
            "temperature_c": m.temperature_ambient,
            "humidity_rh": m.humidity_ambient,
        }
        upload(data)
        print("[OK]", data)
        time.sleep(INTERVAL)
