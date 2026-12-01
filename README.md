# SHA-256 Integrity Verifier 🔒

A Python command-line utility for generating cryptographic hashes and verifying file authenticity against tampering, inspired by **Harvard CS50's Introduction to Cybersecurity (Week 1: Securing Data)**.

## Features
- Generates **SHA-256** cryptographic digests for text strings
- Reads files in 8 KB binary chunks to compute hashes safely even for large files
- Compares calculated file hashes against official checksums to detect tampering or corruption

## How to Run
```bash
python verifier.py
```
