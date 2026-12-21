#!/usr/bin/env python3
"""Decodeert ruwe Powerdale Nexxtender CDR-export (hex-regels) naar JSON-sessies.
Gebruik: python3 decode_cdr.py <CDR-bestand> [uitvoer.json]
Record (32 bytes): 02 + 11x00 | start(unix LE) | meter_begin(Wh) | stop(unix) | meter_eind(Wh) | reden | 00 | crc16
"""
import sys, json, datetime

REASONS = {0x40: "Afgebroken / geen energie", 0x44: "Normaal gestopt", 0x45: "Normaal gestopt",
           0x46: "Gestopt", 0x4d: "Normaal gestopt", 0x50: "Gestopt"}

def decode(path):
    out = []
    for line in open(path):
        parts = line.split()
        if parts and parts[0] == '<':
            b = bytes.fromhex(parts[3])
            s = int.from_bytes(b[12:16], 'little'); ms = int.from_bytes(b[16:20], 'little')
            e = int.from_bytes(b[20:24], 'little'); me = int.from_bytes(b[24:28], 'little')
            r = b[28]
            out.append({
                "start": datetime.datetime.fromtimestamp(s).isoformat(),
                "stop": datetime.datetime.fromtimestamp(e).isoformat(),
                "durMin": round((e - s) / 60, 1),
                "wh": me - ms,
                "kwh": round((me - ms) / 1000, 3),
                "reason": r,
                "reasonTxt": REASONS.get(r, "Onbekend (%02x)" % r),
            })
    return out

if __name__ == "__main__":
    data = decode(sys.argv[1])
    dest = sys.argv[2] if len(sys.argv) > 2 else "sessions.json"
    json.dump(data, open(dest, "w"), indent=1)
    print(f"{len(data)} sessies, totaal {sum(s['kwh'] for s in data):.3f} kWh -> {dest}")
