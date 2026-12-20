"""In-memory smart-house and RFID access simulator; no hardware or radio access."""
import argparse

class House:
    def __init__(self, valid_cards=None):
        self.devices = {'led': False, 'fan': False, 'curtain': False}
        self.valid_cards = set(valid_cards or {'DEMO-1234'})
        self.door_locked = True

    def set_device(self, name, enabled):
        if name not in self.devices: raise ValueError(f'Unknown device: {name}')
        self.devices[name] = bool(enabled)

    def scan_card(self, card):
        granted = card in self.valid_cards
        self.door_locked = not granted
        return granted

    def status(self): return {'devices': dict(self.devices), 'door_locked': self.door_locked}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--card', default='DEMO-1234', help='demo RFID card ID')
    a = p.parse_args()
    h = House(); h.set_device('led', True); granted = h.scan_card(a.card)
    print('SIMULATION ONLY — no devices or RFID readers are connected.')
    print(f'Card access: {"granted" if granted else "denied"}')
    print(h.status())

if __name__ == '__main__': main()
