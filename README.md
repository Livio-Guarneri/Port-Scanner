# Port Scanner

A simple multithreaded TCP port scanner written in Python.

## Features

- IPv4 address validation
- Custom port range selection
- Known service detection (HTTP, HTTPS, SSH, DNS, FTP, ...)
- Multithreaded scanning using ThreadPoolExecutor
- Scan duration measurement
- TCP port scanning

## Requirements

- Python 3.10+

## Installation

Clone the repository:

```bash
git clone https://github.com/TON-PSEUDO/port-scanner.git
cd port-scanner
```

## Usage

Run:

```bash
python main.py
```

Example:

```text
Veuillez entrer l'adresse IP à scanner : 8.8.8.8

Veuillez entrer la borne inférieure de port à scanner : 1

Veuillez entrer la borne supérieure de port à scanner : 1024

53-DNS : Ouvert
443-HTTPS : Ouvert
853 : Ouvert

Temps écoulé : 0.87s
```

## Technologies Used

- Python
- socket
- concurrent.futures.ThreadPoolExecutor
- time

## What I Learned

This project helped me learn:

- Network sockets
- TCP port scanning
- IPv4 validation
- Multithreading
- Thread pools with ThreadPoolExecutor
- Performance optimization# Port-Scanner
