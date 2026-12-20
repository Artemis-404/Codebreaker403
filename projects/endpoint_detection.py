"""Rules over a supplied JSON event list; does not collect keystrokes or telemetry."""
import argparse
import json
from pathlib import Path

SAMPLE_EVENTS = [
    {'type':'process_start','name':'editor'},
    {'type':'file_access','path':'/tmp/lab.txt'},
    {'type':'keyboard_hook_install','process':'unknown-demo'},
    {'type':'credential_store_read','process':'unknown-demo'},
]


def detect(events):
    alerts = []
    for i, event in enumerate(events):
        if event.get('type') == 'keyboard_hook_install': alerts.append((i, 'Review unexpected keyboard hook installation'))
        if event.get('type') == 'credential_store_read': alerts.append((i, 'Review access to credential stores'))
    return alerts


def main():
    p = argparse.ArgumentParser(description=__doc__); p.add_argument('events', nargs='?', type=Path); a = p.parse_args()
    events = json.loads(a.events.read_text()) if a.events else SAMPLE_EVENTS
    print('SYNTHETIC/PROVIDED EVENT REVIEW — no keylogging or endpoint collection occurs.')
    findings = detect(events)
    if not findings: print('No configured rule matches.')
    for index, message in findings: print(f'event[{index}]: {message}')

if __name__ == '__main__': main()
