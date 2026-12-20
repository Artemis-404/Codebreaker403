# Runnable project suite

Small, independently runnable Python projects. The cryptography utility and classifier are functional tools; offensive-security topics are represented by safe local simulations or defensive analysis, not attack tooling. No component captures traffic, monitors keystrokes, disrupts Wi-Fi, or embeds executable payloads.

## Quick start

Python 3.10+

```bash
python -m venv .venv
. .venv/bin/activate        # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

Run from this folder:

```bash
python -m projects.rsa_tool --help
python -m projects.scam_classifier --help
python -m projects.packet_game --help
python -m projects.iot_simulator --help
python -m projects.file_triage --help
python -m projects.crypto_channel_demo
python -m projects.wireless_audit
python -m projects.endpoint_detection
```

## Projects

| Project | Run | Description |
|---|---|---|
| RSA Crypto Tool | `python -m projects.rsa_tool` | Generate keys and encrypt/decrypt small files using RSA-OAEP with SHA-256 (hybrid envelope for larger input). |
| Banking/Scam Classifier | `python -m projects.scam_classifier` | Train and evaluate a reproducible logistic-regression model on explicitly synthetic data. Not a real fraud detector. |
| Packet Puzzle Game | `python -m projects.packet_game` | Classify provided sample packet records and score a terminal puzzle; reads no live network traffic. |
| IoT House Simulator | `python -m projects.iot_simulator` | Simulate device controls and RFID access decisions in memory; connects to no hardware. |
| File Triage | `python -m projects.file_triage PATH` | Defensive metadata and hash report for files; does not execute, extract, or modify samples. |
| Crypto Channel Demo | `python -m projects.crypto_channel_demo` | In-memory signature verification and tamper demonstration; opens no network listener. |
| Wireless Config Audit | `python -m projects.wireless_audit` | Review a local JSON configuration against basic secure Wi-Fi settings; sends no frames. |
| Endpoint Event Detector | `python -m projects.endpoint_detection` | Detect suspicious patterns in a supplied synthetic event log; does not record keystrokes. |

See `PROJECTS.md` for implementation details and safety boundaries. Only test security tools against systems you own or are explicitly authorized to assess.
