"""Offline packet-classification puzzle. It never captures live traffic."""
import argparse
import json
from pathlib import Path

SAMPLES = [
    {"src":"10.0.0.8", "dst":"10.0.0.1", "protocol":"DNS", "port":53, "bytes":84, "answer":"DNS"},
    {"src":"10.0.0.4", "dst":"203.0.113.8", "protocol":"TCP", "port":443, "bytes":512, "answer":"HTTPS"},
    {"src":"10.0.0.7", "dst":"10.0.0.9", "protocol":"UDP", "port":9999, "bytes":96, "answer":"OTHER"},
    {"src":"10.0.0.2", "dst":"10.0.0.3", "protocol":"TCP", "port":22, "bytes":120, "answer":"SSH"},
]
RULES = {53: 'DNS', 443: 'HTTPS', 22: 'SSH'}


def classify(packet):
    if packet.get('protocol') == 'UDP' and packet.get('port') == 53: return 'DNS'
    return RULES.get(packet.get('port'), 'OTHER')


def play(records=SAMPLES):
    score = 0
    for i, packet in enumerate(records, 1):
        guess = classify(packet)
        expected = packet['answer']
        ok = guess == expected
        score += int(ok)
        print(f"{i}. {packet['protocol']} {packet['src']}:{packet['port']} -> {packet['dst']} ({packet['bytes']} bytes): {guess} {'✓' if ok else '✗'}")
    print(f"Score: {score}/{len(records)}")
    return score


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--input', type=Path, help='JSON array of offline sample records')
    a = p.parse_args()
    records = json.loads(a.input.read_text()) if a.input else SAMPLES
    print('OFFLINE SAMPLE PUZZLE — no network capture is performed.')
    play(records)

if __name__ == '__main__': main()
