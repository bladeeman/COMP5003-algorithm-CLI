import random
from math import gcd


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True


def generate_prime():
    p = random.randint(100, 300)
    while not is_prime(p):
        p = random.randint(100, 300)
    return p


def mod_inverse(e, phi):
    old_r, r = e, phi
    old_s, s = 1, 0

    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s

    if old_r != 1:
        return None
    return old_s % phi

# Key generation
def generate_keys():
    print("\ngenerating RSA keys...")

    p = generate_prime()
    q = generate_prime()
    n = p * q
    phi = (p - 1) * (q - 1)

    e = 65537
    if gcd(e, phi) != 1:
        e = 3

    d = mod_inverse(e, phi)

    print("\nyour keys are ready for use")
    return (e, n), (d, n)


def encrypt(message, e, n):
    return [pow(ord(c), e, n) for c in message]


def decrypt(cipher_nums, d, n):
    return ''.join(chr(pow(num, d, n)) for num in cipher_nums)


def run():
    print("=== simple RSA encryption tool ===")
    print("this tool can encrypt or decrypt a message using RSA\n")

    user_choice = input("do you want to use your own keys? (y/n): ").lower()

    if user_choice == "y":
        print("\nenter your keys:")
        e = int(input("  public exponent (e): "))
        d = int(input("  private exponent (d): "))
        n = int(input("  modulus - shared number (n): "))
        public_key = (e, n)
        private_key = (d, n)
    else:
        public_key, private_key = generate_keys()
        print("\npublic Key (use this to encrypt - e):", public_key)
        print("private Key (use this to decrypt - d):", private_key)

    action = input("\ndo you want to (e)ncrypt or (d)ecrypt? ").lower()

    if action == "e":
        msg = input("\nenter the message you want to encrypt: ")
        cipher = encrypt(msg, public_key[0], public_key[1])
        print("\nencrypted message (save these numbers):")
        print(cipher)

    elif action == "d":
        print("\nenter the numbers to decrypt (separated by spaces).")
        nums = list(map(int, input("numbers: ").split()))
        plain = decrypt(nums, private_key[0], private_key[1])
        print("\ndecrypted message:")
        print(plain)

    else:
        print("invalid option")


if __name__ == "__main__":
    run()
