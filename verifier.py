import hashlib
import os

def hash_text(text, algorithm="sha256"):
    h = hashlib.new(algorithm)
    h.update(text.encode("utf-8"))
    return h.hexdigest()

def hash_file(filepath, algorithm="sha256"):
    if not os.path.isfile(filepath):
        return None
    h = hashlib.new(algorithm)
    with open(filepath, "rb") as f:
        while chunk := f.read(8192):
            h.update(chunk)
    return h.hexdigest()

if __name__ == "__main__":
    print("=== Cryptographic Hash & Integrity Verifier ===")
    print("1. Generate SHA-256 hash from text")
    print("2. Verify file integrity using SHA-256")
    choice = input("\nSelect an option (1 or 2): ").strip()

    if choice == "1":
        secret = input("Enter text to hash: ")
        print(f"\nSHA-256 Digest:\n{hash_text(secret)}")
    elif choice == "2":
        path = input("Enter file path to check: ").strip()
        digest = hash_file(path)
        if not digest:
            print("Error: File not found.")
        else:
            print(f"\nCalculated SHA-256:\n{digest}")
            expected = input("Paste expected SHA-256 (or press Enter to skip): ").strip().lower()
            if expected:
                if digest == expected:
                    print("MATCH: File integrity verified (untampered)!")
                else:
                    print("WARNING: Hash mismatch! File may be corrupted or tampered with.")
    else:
        print("Invalid option selected.")
