"""
File Hash Checker (Digital Forensics)
-------------------------------------
Computes MD5 and SHA-256 hashes of a file. In digital forensics,
hashes are used to prove that a file (evidence) has not been changed.

Run:  python3 file_hash_checker.py <file-path>
"""

import hashlib
import sys


def file_hash(path: str, algorithm: str) -> str:
    """Return the hex digest of a file using the given algorithm."""
    hasher = hashlib.new(algorithm)
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python3 file_hash_checker.py <file-path>")
        return
    path = sys.argv[1]
    print("File   :", path)
    print("MD5    :", file_hash(path, "md5"))
    print("SHA-256:", file_hash(path, "sha256"))


if __name__ == "__main__":
    main()
