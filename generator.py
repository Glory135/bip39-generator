from pathlib import Path
from hashlib import sha256
import secrets

# Valid entropy sizes defined by BIP-39
VALID_ENTROPY = {128, 160, 192, 224, 256}


def load_wordlist(file_path: str) -> list[str]:
    """
    Load and validate a BIP-39 wordlist.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Wordlist not found: {file_path}")

    words = [
        line.strip()
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]

    if len(words) != 2048:
        raise ValueError(
            f"BIP-39 wordlist must contain exactly 2048 words "
            f"(found {len(words)})."
        )

    if len(set(words)) != 2048:
        raise ValueError("Wordlist contains duplicate words.")

    return words


def entropy_to_mnemonic(entropy: bytes, wordlist: list[str]):
    entropy_bits = len(entropy) * 8

    checksum_length = entropy_bits // 32

    entropy_binary = format(
        int.from_bytes(entropy, "big"),
        f"0{entropy_bits}b",
    )

    hash_binary = format(
        int.from_bytes(sha256(entropy).digest(), "big"),
        "0256b",
    )

    checksum = hash_binary[:checksum_length]

    combined = entropy_binary + checksum

    words = []

    for i in range(0, len(combined), 11):
        index = int(combined[i:i + 11], 2)
        words.append(wordlist[index])

    return {
        "mnemonic": " ".join(words),
        "entropy_hex": entropy.hex(),
        "entropy_binary": entropy_binary,
        "checksum": checksum,
    }


def generate_mnemonic(wordlist, entropy_bits=128):
    entropy = secrets.token_bytes(entropy_bits // 8)
    return entropy_to_mnemonic(entropy, wordlist)


# def generate_mnemonic(
#     wordlist: list[str],
#     entropy_bits: int = 128,
# ) -> str:
#     """
#     Generate a BIP-39 mnemonic.

#     entropy_bits:
#         128 -> 12 words
#         160 -> 15 words
#         192 -> 18 words
#         224 -> 21 words
#         256 -> 24 words
#     """

#     if entropy_bits not in VALID_ENTROPY:
#         raise ValueError(
#             f"Entropy must be one of {sorted(VALID_ENTROPY)}"
#         )

#     entropy = secrets.token_bytes(entropy_bits // 8)

#     return entropy_to_mnemonic(entropy, wordlist)


if __name__ == "__main__":

    wordlist = load_wordlist("wordlist.txt")

    mnemonic = generate_mnemonic(
        wordlist,
        entropy_bits=128,
    )

    print("\nGenerated Mnemonic:\n")
    print(mnemonic)