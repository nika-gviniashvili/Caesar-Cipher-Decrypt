
ciphertext = "Hvs Eiwqy Pfckb Tcl Xiadg Cjsf Hvs Zonm Rcu."

def decrypt(ciphertext, shift):
    result = []
    for char in ciphertext:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            result.append(chr((ord(char) - start - shift) % 26 + start))
        else:
            result.append(char)
    return ''.join(result)

for shift in range(26):
    print(f"Shift {shift}: {decrypt(ciphertext, shift)}")