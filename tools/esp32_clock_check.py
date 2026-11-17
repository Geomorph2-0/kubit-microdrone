"""Read classic ESP32 clock diagnostics using the installed esptool 4.12 API.

Run in the ESP-IDF v5.5 Python environment. Uses automatic reset and 115200 baud,
without uploading a stub, changing baud, writing flash or burning eFuses.
The reported estimates are diagnostic evidence, not a frequency measurement.
"""
import argparse
import sys
import time

import esptool
from esptool.targets.esp32 import ESP32ROM
from serial import SerialException


def read_sample(esp):
    uart_raw = esp.read_reg(esp.UART_CLKDIV_REG)
    calibration_raw = esp.read_reg(esp.RTCCALICFG1)
    calibration = (calibration_raw >> esp.TIMERS_RTC_CALI_VALUE_S) & esp.TIMERS_RTC_CALI_VALUE
    oscillator_calibration = esp.read_efuse(4) & 0xFF
    uart_mhz = esp._port.baudrate * (uart_raw & esp.UART_CLKDIV_MASK) / 1e6 / esp.XTAL_CLK_DIVIDER
    rom_mhz = calibration * 15625 * oscillator_calibration / 40 / 1e6
    return uart_raw, calibration_raw, oscillator_calibration, uart_mhz, rom_mhz


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', default='/dev/ttyUSB0')
    args = parser.parse_args()
    esp = None
    connected = False
    try:
        print(f'esptool {esptool.__version__}; {args.port}; 115200 baud; automatic reset')
        esp = ESP32ROM(args.port, baud=115200)
        esp.connect(mode='default_reset', attempts=3)
        connected = True
        if esp.sync_stub_detected:
            print('A stub is already running. Unplug/reconnect USB and rerun once.', file=sys.stderr)
            return 1
        print('Chip:', esp.get_chip_description())
        print('Reading UART divider and ROM calibration inputs (three samples):')
        for index in range(3):
            uart, cal, ck8m, uart_mhz, rom_mhz = read_sample(esp)
            print(f'{index + 1}: UART_CLKDIV=0x{uart:08x} RTC_CALI=0x{cal:08x} CK8M_CAL=0x{ck8m:02x}')
            print(f'   UART-based estimate: {uart_mhz:.3f} MHz; ROM-calibration estimate: {rom_mhz:.3f} MHz')
            if not ck8m or not ((cal >> esp.TIMERS_RTC_CALI_VALUE_S) & esp.TIMERS_RTC_CALI_VALUE):
                print('   Calibration input is zero; do not interpret the ROM estimate as a clock frequency.')
            time.sleep(0.1)
        print('Share the complete output. No crystal setting has been selected or changed.')
        return 0
    except (esptool.FatalError, SerialException, OSError) as exc:
        print(f'Diagnostic stopped: {exc}', file=sys.stderr)
        print('Do not repeat in a loop; share this error and check the USB connection.', file=sys.stderr)
        return 1
    finally:
        if esp is not None:
            try:
                if connected:
                    esp.hard_reset()
            finally:
                esp._port.close()


if __name__ == '__main__':
    sys.exit(main())
