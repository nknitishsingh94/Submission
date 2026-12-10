import hashlib
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa


# Store vehicle details: {number_plate: {"Owner": ..., "Model": ...}}
vehicles = {}

# RSA Key Pair and last created signature
private_key = None
public_key = None
saved_signature = None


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

    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048,
    )
    public_key = private_key.public_key()
    saved_signature = None

    public_pem = public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    ).decode("utf-8")

    print("\nPublic and Private Keys generated successfully!")
    print("Public Key (PEM):")
    print(public_pem.strip())


# 3. Create Digital Signature
def create_signature():
    global saved_signature

    if private_key is None:
        print("\nError: Please generate public-private keys first!")
        return

    message = input("Enter message to sign: ")
    if not message:
        print("\nError: Message cannot be empty!")
        return

    signature = private_key.sign(
        message.encode("utf-8"),
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH,
        ),
        hashes.SHA256(),
    )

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


# 6. Get Vehicle Details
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
        print("2. Generate Public-Private Keys")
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
