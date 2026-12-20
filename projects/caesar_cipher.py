"""
Caesar Cipher
-------------
A classic cryptography project. Each letter is shifted by a fixed
number of positions in the alphabet. It is the simplest form of
encryption and a great way to understand how ciphers work.

Run:  python3 caesar_cipher.py
"""


def caesar(text: str, shift: int) -> str:
    """Encrypt/decrypt text by shifting letters. Use negative shift to decrypt."""
    result = []
    for char in text:
        if char.isalpha():
            base = ord("A") if char.isupper() else ord("a")
            result.append(chr((ord(char) - base + shift) % 26 + base))
        else:
            result.append(char)
    return "".join(result)


def main() -> None:
    message = input("Enter message: ")
    shift = int(input("Enter shift (1-25): "))
    encrypted = caesar(message, shift)
    print("Encrypted:", encrypted)
    print("Decrypted:", caesar(encrypted, -shift))


if __name__ == "__main__":
    main()
