# Simple Encryption & Decryption Program in Python (Caesar Cipher)

def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():  # Only shift letters
            ascii_offset = 65 if char.isupper() else 97
            result += chr((ord(char) - ascii_offset + shift) % 26 + ascii_offset)
        else:
            result += char  # Keep spaces, numbers, symbols unchanged
    return result

def decrypt(text, shift):
    return encrypt(text, -shift)  # Just reverse the shift


# --- Example usage ---
if __name__ == "__main__":
    message = input("Enter a message: ")
    shift = int(input("Enter shift value (e.g., 3): "))

    encrypted = encrypt(message, shift)
    print("Encrypted:", encrypted)

    decrypted = decrypt(encrypted, shift)
    print("Decrypted:", decrypted)
