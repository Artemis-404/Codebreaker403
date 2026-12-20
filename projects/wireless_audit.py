"""Offline wireless configuration checker; sends no frames or probes."""
import argparse
import json
from pathlib import Path


def audit(config):
    findings = []
    encryption = str(config.get('encryption', '')).upper()
    if encryption not in {'WPA2-AES', 'WPA3'}: findings.append('Use WPA2-AES or WPA3; avoid open/WEP/TKIP configurations.')
    if config.get('wps_enabled', False): findings.append('Disable WPS where feasible.')
    if not config.get('ssid_broadcast', True): findings.append('Hidden SSIDs are not a security control; use strong authentication instead.')
    if int(config.get('password_length', 0)) < 14: findings.append('Use a long, unique Wi-Fi passphrase (14+ characters recommended).')
    return findings


def main():
    p = argparse.ArgumentParser(description=__doc__); p.add_argument('config', nargs='?', type=Path); a = p.parse_args()
    sample = {'encryption':'WPA2-AES','wps_enabled':True,'ssid_broadcast':True,'password_length':10}
    config = json.loads(a.config.read_text()) if a.config else sample
    findings = audit(config)
    print('OFFLINE CONFIGURATION REVIEW — no wireless interfaces are accessed.')
    if findings:
        for item in findings: print(f'- {item}')
    else: print('No basic configuration issues detected; this is not a full security assessment.')

if __name__ == '__main__': main()
