import hashlib
import math
import secrets

try:
    from cryptography.exceptions import InvalidSignature
    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.asymmetric import padding, rsa

    HAS_CRYPTOGRAPHY = True
except ImportError:
    HAS_CRYPTOGRAPHY = False


# Store vehicle details: {number_plate: {"Owner": ..., "Model": ...}}
vehicles = {}

# Public-Private Key Pair and last created signature
private_key = None
public_key = None
saved_signature = None


def _is_probable_prime(n, rounds=20):
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0:
        return False

    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1

    for _ in range(rounds):
        a = secrets.randbelow(n - 3) + 2
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def _generate_prime(bits=256):
    while True:
        candidate = secrets.randbits(bits) | (1 << (bits - 1)) | 1
        if _is_probable_prime(candidate):
            return candidate


def _mod_inverse(e, phi):
    old_r, r = e, phi
    old_s, s = 1, 0
    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
    return old_s % phi


def normalize_plate(plate):
    return " ".join(plate.strip().upper().split())


# 1. SHA-256 Hashing
def generate_hash():
    message = input("Enter your message: ")
    if not message:
        print("\nError: Message cannot be empty!")
        return

    sha256_hash = hashlib.sha256(message.encode("utf-8")).hexdigest()
    print("\nSHA-256 Hash:")
    print(sha256_hash)


# 2. Generate Public-Private Key Pair
def generate_keys():
    global private_key, public_key, saved_signature

    saved_signature = None

    if HAS_CRYPTOGRAPHY:
        private_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=2048,
        )
        public_key = private_key.public_key()

        public_pem = public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo,
        ).decode("utf-8")

        print("\nPublic and Private Keys generated successfully!")
        print("Public Key (PEM):")
        print(public_pem.strip())
    else:
        e = 65537
        while True:
            p = _generate_prime(256)
            q = _generate_prime(256)
            if p == q:
                continue
            phi = (p - 1) * (q - 1)
            if math.gcd(e, phi) == 1:
                break
        n = p * q
        d = _mod_inverse(e, phi)
        public_key = (e, n)
        private_key = (d, n)

        print("\nPublic and Private Keys generated successfully!")
        print(f"Public Key (e, n): ({e}, {hex(n)})")


# 3. Sign a Message
def create_signature():
    global saved_signature

    if private_key is None:
        print("\nError: Please generate public-private keys first!")
        return

    message = input("Enter message to sign: ")
    if not message:
        print("\nError: Message cannot be empty!")
        return

    if HAS_CRYPTOGRAPHY:
        signature = private_key.sign(
            message.encode("utf-8"),
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH,
            ),
            hashes.SHA256(),
        )
    else:
        d, n = private_key
        digest = hashlib.sha256(message.encode("utf-8")).digest()
        msg_int = int.from_bytes(digest, "big")
        sig_int = pow(msg_int, d, n)
        byte_len = (n.bit_length() + 7) // 8
        signature = sig_int.to_bytes(byte_len, "big")

    saved_signature = signature
    print("\nDigital Signature Created!")
    print("Signature (hex):")
    print(signature.hex())


# 4. Verify Digital Signature
def verify_signature():
    if public_key is None:
        print("\nError: Please generate public-private keys first!")
        return

    message = input("Enter message to verify: ")
    if not message:
        print("\nError: Message cannot be empty!")
        return

    if saved_signature is not None:
        sig_input = input(
            "Enter signature hex (or press Enter to use last signature): "
        ).strip()
    else:
        sig_input = input("Enter signature hex: ").strip()

    if sig_input:
        try:
            signature_to_check = bytes.fromhex(sig_input)
        except ValueError:
            print("\nSignature is INVALID! (Not a valid hex string)")
            return
    elif saved_signature is not None:
        signature_to_check = saved_signature
    else:
        print("\nError: No signature available. Create a signature first!")
        return

    if HAS_CRYPTOGRAPHY:
        try:
            public_key.verify(
                signature_to_check,
                message.encode("utf-8"),
                padding.PSS(
                    mgf=padding.MGF1(hashes.SHA256()),
                    salt_length=padding.PSS.MAX_LENGTH,
                ),
                hashes.SHA256(),
            )
            print("\nSignature is VALID!")
        except InvalidSignature:
            print("\nSignature is INVALID!")
    else:
        e, n = public_key
        sig_int = int.from_bytes(signature_to_check, "big")
        digest = hashlib.sha256(message.encode("utf-8")).digest()
        expected_int = int.from_bytes(digest, "big")
        if 0 <= sig_int < n and pow(sig_int, e, n) == expected_int:
            print("\nSignature is VALID!")
        else:
            print("\nSignature is INVALID!")


# 5. Register Vehicle
def register_vehicle():
    number_plate = normalize_plate(input("Enter Vehicle Number Plate: "))
    if not number_plate:
        print("\nError: Number plate cannot be empty!")
        return

    if number_plate in vehicles:
        print(f"\nError: Vehicle Number Plate '{number_plate}' already exists!")
        return

    owner = input("Enter Owner Name: ").strip()
    model = input("Enter Vehicle Model: ").strip()
    if not owner or not model:
        print("\nError: Owner name and model cannot be empty!")
        return

    vehicles[number_plate] = {
        "Owner": owner,
        "Model": model,
    }
    print(f"\nVehicle '{number_plate}' registered successfully!")


# 6. Retrieve Vehicle
def get_vehicle():
    number_plate = normalize_plate(input("Enter Vehicle Number Plate: "))
    if not number_plate:
        print("\nError: Number plate cannot be empty!")
        return

    if number_plate in vehicles:
        details = vehicles[number_plate]
        print("\nVehicle Details")
        print("----------------------")
        print("Number Plate:", number_plate)
        print("Owner       :", details["Owner"])
        print("Model       :", details["Model"])
    else:
        print(f"\nError: Vehicle Number Plate '{number_plate}' not found!")


def main():
    while True:
        print("\n================================")
        print(" CRYPTOGRAPHY AND BLOCKCHAIN")
        print("================================")
        print("1. Generate SHA-256 Hash")
        print("2. Generate Public-Private Key Pair")
        print("3. Create Digital Signature")
        print("4. Verify Digital Signature")
        print("5. Register Vehicle")
        print("6. Get Vehicle Details")
        print("7. Exit")
        print("================================")

        try:
            choice = input("Enter your choice (1-7): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting program...")
            break

        if choice == "1":
            generate_hash()
        elif choice == "2":
            generate_keys()
        elif choice == "3":
            create_signature()
        elif choice == "4":
            verify_signature()
        elif choice == "5":
            register_vehicle()
        elif choice == "6":
            get_vehicle()
        elif choice == "7":
            print("\nThank you for using the application!")
            print("Exiting program...")
            break
        else:
            print("\nInvalid Choice! Please select 1 to 7.")


if __name__ == "__main__":
    main()
