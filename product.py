# Product Cipher Program (User Input + Step-by-Step Substitution View)

def substitution_encrypt(plain_text, key):
    print("\n🔹 Substitution (Encryption Step):")
    cipher_text = ""
    for char in plain_text:
        if char.isalpha():
            shift = 65 if char.isupper() else 97
            new_char = chr((ord(char) - shift + key) % 26 + shift)
            cipher_text += new_char
            print(f"{char} → {new_char}")
        else:
            cipher_text += char
    return cipher_text


def substitution_decrypt(cipher_text, key):
    print("\n🔹 Substitution (Decryption Step):")
    plain_text = ""
    for char in cipher_text:
        if char.isalpha():
            shift = 65 if char.isupper() else 97
            new_char = chr((ord(char) - shift - key) % 26 + shift)
            plain_text += new_char
            print(f"{char} → {new_char}")
        else:
            plain_text += char
    return plain_text


def transposition_encrypt(plain_text, key):
    print("\n🔹 Transposition (Encryption Step):")
    num_cols = len(key)
    num_rows = len(plain_text) // num_cols + (len(plain_text) % num_cols != 0)
    matrix = [['' for _ in range(num_cols)] for _ in range(num_rows)]

    # Fill the matrix row-wise
    idx = 0
    for r in range(num_rows):
        for c in range(num_cols):
            if idx < len(plain_text):
                matrix[r][c] = plain_text[idx]
                idx += 1

    print("\nMatrix before column rearrangement:")
    for row in matrix:
        print(row)

    sorted_key_indices = sorted(range(len(key)), key=lambda x: key[x])
    cipher_text = ''.join([''.join([matrix[r][c] for r in range(num_rows)]) for c in sorted_key_indices])

    print("\nColumn order after applying key:", sorted_key_indices)
    return cipher_text


def transposition_decrypt(cipher_text, key):
    print("\n🔹 Transposition (Decryption Step):")
    num_cols = len(key)
    num_rows = len(cipher_text) // num_cols
    sorted_key_indices = sorted(range(len(key)), key=lambda x: key[x])
    
    matrix = [['' for _ in range(num_cols)] for _ in range(num_rows)]
    
    # Fill by column according to sorted key
    idx = 0
    for c in sorted_key_indices:
        for r in range(num_rows):
            matrix[r][c] = cipher_text[idx]
            idx += 1

    print("\nMatrix after column rearrangement (decryption):")
    for row in matrix:
        print(row)

    plain_text = ''.join([''.join(row) for row in matrix])
    return plain_text.strip()


def product_encrypt(plain_text, sub_key, trans_key):
    step1 = substitution_encrypt(plain_text, sub_key)
    step2 = transposition_encrypt(step1, trans_key)
    return step2


def product_decrypt(cipher_text, sub_key, trans_key):
    step1 = transposition_decrypt(cipher_text, trans_key)
    step2 = substitution_decrypt(step1, sub_key)
    return step2


# MAIN PROGRAM
if __name__ == "__main__":
    print("=== PRODUCT CIPHER PROGRAM ===")

    plaintext = input("Enter Plaintext: ").upper().replace(" ", "")
    sub_key = int(input("Enter Substitution Key (number): "))
    trans_key = input("Enter Transposition Key (e.g., 4312567): ")

    print("\nPlaintext:", plaintext)

    encrypted = product_encrypt(plaintext, sub_key, trans_key)
    print("\n✅ Encrypted Text:", encrypted)

    decrypted = product_decrypt(encrypted, sub_key, trans_key)
    print("\n✅ Decrypted Text:", decrypted)
