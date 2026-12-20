# Project catalogue

Runnable implementations are in [`projects/`](projects/README.md). This catalogue describes each project and the implementation's scope. Dual-use topics use defensive analysis or isolated simulations; no project captures keystrokes or traffic, embeds payloads, or disrupts wireless networks.

## Security research & labs

### Malware Analysis & Payload Detection Research
Studied file-structure manipulation and payload-related techniques, with an emphasis on recognizing suspicious content and understanding delivery risks. The original experiment included a Python utility for examining how content can be embedded in common file formats. Any future public version should prioritize safe, inert samples and defensive analysis—never operational payloads.

**Focus:** Python · file formats · malware analysis · detection

### MITM Simulation with ECDSA & OpenSSH
Built a controlled Kali Linux client/server simulation to explore man-in-the-middle threat models, key exchange, and encrypted program transfer. Used socket programming and OpenSSH as part of the experiment, with cryptographic principles as the focus.

**Focus:** Python · sockets · ECDSA · OpenSSH · network security

### Wireless Security Assessment (ESP8266)
Prototyped an access-point-based wireless security lab to demonstrate risks such as deauthentication and rogue access points. Intended for an isolated test network with owned devices and explicit authorization.

**Focus:** ESP8266 · Wi-Fi security · embedded systems

### Windows Keylogger Lab Study
Explored keystroke-capture behavior using Meterpreter in a controlled post-exploitation lab to understand endpoint exposure and defensive detection. This description is educational; do not deploy monitoring software on devices without informed authorization.

**Focus:** Windows · Metasploit · endpoint security · defensive analysis

## Cryptography & software

### RSA Cryptographic Encoding & Decoding Tool
Implemented an application for experimenting with RSA encryption and decryption, public/private keys, and secure key handling.

**Focus:** Python · RSA · public-key cryptography

### Network Packet GUI Game (C++)
Created an interactive C++ game whose logic uses network packet capture, classification, and sorting. The project combined networking fundamentals with GUI-driven visualization.

**Focus:** C++ · networking · packet analysis · GUI

## Embedded systems & IoT

### ESP32 IoT Devices System
Designed a prototype house model with wireless control of devices such as LEDs, fans, and curtains through a custom mobile app. Added RFID-based door access behavior for valid and invalid cards.

**Focus:** ESP32 · IoT · RFID · mobile control · embedded systems

## Data science & machine learning

### ML Banking & Scam Susceptibility Classifier
Trained a logistic-regression model on a banking dataset to predict service subscription and examine customer susceptibility to scams. Worked through data cleaning, feature selection, model training, and evaluation using accuracy, precision, and recall.

**Focus:** Python · Pandas · scikit-learn · logistic regression · evaluation

---

## Project publishing checklist

For each public project, add its repository/demo link, a clear setup guide, screenshots or a short demo, test data provenance, limitations, and lessons learned. For security research, document authorization boundaries and safe lab setup; never publish real credentials, personal data, or weaponized samples.
