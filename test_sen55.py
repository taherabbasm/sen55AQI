from sensirion_i2c_driver import LinuxI2cTransceiver, I2cConnection
from sensirion_i2c_sen5x import Sen5xI2cDevice
import time

with LinuxI2cTransceiver('/dev/i2c-1') as i2c:
    dev = Sen5xI2cDevice(I2cConnection(i2c))
    dev.start_measurement()
    time.sleep(1)
    while True:
        m = dev.read_measured_values()
        print(f"PM2.5: {m.mass_concentration_pm2p5:.2f} µg/m³, "
              f"T: {m.temperature_ambient:.2f} °C, H: {m.humidity_ambient:.2f}%")
        time.sleep(5)
