"""
Industrial IoT Edge Data Logger - Modbus RTU Frame & CRC16 Test Tool
Simulates Modbus RTU slave sensor payloads for bench testing and parser validation.
"""

import struct
import time
import random


def calculate_crc16(data: bytes) -> bytes:
    """Compute standard Modbus RTU CRC-16 (little-endian)."""
    crc = 0xFFFF
    for byte in data:
        crc ^= byte
        for _ in range(8):
            if crc & 0x0001:
                crc = (crc >> 1) ^ 0xA001
            else:
                crc >>= 1
    return struct.pack("<H", crc)


def build_modbus_response(slave_id: int, func_code: int, registers: list[int]) -> bytes:
    """Build a valid Modbus RTU response frame from 16-bit register values."""
    byte_count = len(registers) * 2
    payload = struct.pack(">BBB", slave_id, func_code, byte_count)
    for reg in registers:
        payload += struct.pack(">H", reg)
    return payload + calculate_crc16(payload)


if __name__ == "__main__":
    print("Starting Mock Industrial Sensor (Modbus RTU Slave ID: 0x01)...")
    try:
        while True:
            # Simulate Temperature (25.0 - 35.0 C scaled x10) and Pressure (100 - 120 kPa)
            temp_raw = random.randint(250, 350)
            press_raw = random.randint(1000, 1200)
            frame = build_modbus_response(slave_id=0x01, func_code=0x03, registers=[temp_raw, press_raw])
            print(f"[TX Frame] Temp={temp_raw/10:.1f}C | Press={press_raw/10:.1f}kPa | HEX: {frame.hex(' ').upper()}")
            time.sleep(1.0)
    except KeyboardInterrupt:
        print("\nSimulation stopped.")
        
