import hashlib
import secrets

def generate_mnemonic(wordlist):
    # 1. Generate 128 bits of random entropy
    entropy_bytes = secrets.token_bytes(16) # 16 bytes = 128 bits
    entropy_bits = bin(int.from_bytes(entropy_bytes, 'big'))[2:].zfill(128)

    # 2. Compute SHA-256 hash to get the checksum
    hash_bits = hashlib.sha256(entropy_bytes).digest()
    hash_string = bin(int.from_bytes(hash_bits, 'big'))[2:].zfill(256)
    
    # 3. Take the first 4 bits as checksum (Entropy length / 32)
    checksum = hash_string[:4]

    # 4. Append checksum to entropy (Total 132 bits)
    combined_bits = entropy_bits + checksum

    # 5. Divide into 12 groups of 11 bits each
    mnemonic = []
    for i in range(0, 132, 11):
        index = int(combined_bits[i:i+11], 2)
        mnemonic.append(wordlist[index])

    return " ".join(mnemonic)

# Example usage with a snippet of your wordlist
# (Ensure 'your_wordlist' contains all 2048 words in order)
your_wordlist = ["abandon", "ability", "able", "about", ...] 

# print(generate_mnemonic(your_wordlist))