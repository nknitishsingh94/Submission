import hashlib
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa


class CryptoVehicleSystem:
    """Manages SHA-256 hashing, RSA digital signatures, and vehicle registration."""

    def __init__(self) -> None:
        self.vehicles: dict[str, dict[str, str]] = {}
        self.private_key: rsa.RSAPrivateKey | None = None
        self.public_key: rsa.RSAPublicKey | None = None
        self.saved_message: str | None = None
        self.saved_signature: bytes | None = None

    @staticmethod
    def _normalize_plate(plate: str) -> str:
        return " ".join(plate.strip().upper().split())

    @staticmethod
    def hash_message(message: str) -> str:
        """Return the SHA-256 hex digest of a message."""
        return hashlib.sha256(message.encode("utf-8")).hexdigest()

    def generate_keys(self) -> str:
        """Generate a new 2048-bit RSA key pair and return the PEM public key."""
        self.private_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=2048,
        )
        self.public_key = self.private_key.public_key()
        self.saved_message = None
        self.saved_signature = None

        public_pem = self.public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo,
        ).decode("utf-8")
        return public_pem

    def sign_message(self, message: str) -> tuple[bool, str]:
        """Sign a message with the private key and return (success, hex_or_error)."""
        if self.private_key is None:
            return False, "Please generate public-private keys first!"
        if not message:
            return False, "Message cannot be empty!"

        signature = self.private_key.sign(
            message.encode("utf-8"),
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH,
            ),
            hashes.SHA256(),
        )
        self.saved_message = message
        self.saved_signature = signature
        return True, signature.hex()

    def verify_signature(
        self, message: str, signature_hex: str | None = None
    ) -> tuple[bool, str]:
        """Verify a message signature against the public key."""
        if self.public_key is None:
            return False, "Please generate public-private keys first!"
        if not message:
            return False, "Message cannot be empty!"

        if signature_hex is not None and signature_hex.strip():
            try:
                signature_bytes = bytes.fromhex(signature_hex.strip())
            except ValueError:
                return False, "Invalid signature format! Expected a valid hex string."
        elif self.saved_signature is not None:
            signature_bytes = self.saved_signature
        else:
            return False, "No saved signature found. Create a signature or enter hex."

        try:
            self.public_key.verify(
                signature_bytes,
                message.encode("utf-8"),
                padding.PSS(
                    mgf=padding.MGF1(hashes.SHA256()),
                    salt_length=padding.PSS.MAX_LENGTH,
                ),
                hashes.SHA256(),
            )
            return True, "Signature is VALID!"
        except InvalidSignature:
            return False, "Signature is INVALID!"

    def register_vehicle(
        self, number_plate: str, owner: str, model: str
    ) -> tuple[bool, str]:
        """Register a vehicle if inputs are non-empty and the plate is unique."""
        normalized_plate = self._normalize_plate(number_plate)
        owner = owner.strip()
        model = model.strip()

        if not normalized_plate:
            return False, "Number plate cannot be empty!"
        if normalized_plate in self.vehicles:
            return False, f"Vehicle Number Plate '{normalized_plate}' already exists!"
        if not owner or not model:
            return False, "Owner name and model cannot be empty!"

        self.vehicles[normalized_plate] = {
            "Owner": owner,
            "Model": model,
        }
        return True, f"Vehicle '{normalized_plate}' registered successfully!"

    def get_vehicle(self, number_plate: str) -> tuple[bool, dict[str, str] | str]:
        """Retrieve registered vehicle details by number plate."""
        normalized_plate = self._normalize_plate(number_plate)
        if not normalized_plate:
            return False, "Number plate cannot be empty!"

        details = self.vehicles.get(normalized_plate)
        if details is None:
            return False, f"Error: Vehicle Number Plate '{normalized_plate}' not found!"

        return True, {
            "Number Plate": normalized_plate,
            "Owner": details["Owner"],
            "Model": details["Model"],
        }


def handle_generate_hash(app: CryptoVehicleSystem) -> None:
    message = input("Enter your message: ")
    if not message:
        print("\nMessage cannot be empty!")
        return
    print("\nSHA-256 Hash:")
    print(app.hash_message(message))


def handle_generate_keys(app: CryptoVehicleSystem) -> None:
    public_pem = app.generate_keys()
    print("\nKeys generated successfully!")
    print("Public Key (PEM):")
    print(public_pem.strip())


def handle_create_signature(app: CryptoVehicleSystem) -> None:
    if app.private_key is None:
        print("\nPlease generate keys first!")
        return

    message = input("Enter message to sign: ")
    ok, result = app.sign_message(message)
    if not ok:
        print(f"\n{result}")
        return

    print("\nDigital Signature Created!")
    print("Signature (hex):")
    print(result)


def handle_verify_signature(app: CryptoVehicleSystem) -> None:
    if app.public_key is None:
        print("\nPlease generate keys first!")
        return

    message = input("Enter message to verify: ")
    sig_prompt = (
        "Enter signature hex (press Enter to use last created signature): "
        if app.saved_signature is not None
        else "Enter signature hex: "
    )
    signature_hex = input(sig_prompt)

    ok, result = app.verify_signature(message, signature_hex)
    print(f"\n{result}")


def handle_register_vehicle(app: CryptoVehicleSystem) -> None:
    number_plate = input("Enter Vehicle Number Plate: ")
    owner = input("Enter Owner Name: ")
    model = input("Enter Vehicle Model: ")
    _, message = app.register_vehicle(number_plate, owner, model)
    print(f"\n{message}")


def handle_get_vehicle(app: CryptoVehicleSystem) -> None:
    number_plate = input("Enter Vehicle Number Plate: ")
    ok, result = app.get_vehicle(number_plate)
    if not ok:
        print(f"\n{result}")
        return

    print("\nVehicle Details")
    print("----------------------")
    print(f"Number Plate : {result['Number Plate']}")
    print(f"Owner        : {result['Owner']}")
    print(f"Model        : {result['Model']}")


def print_menu() -> None:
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


def main() -> None:
    app = CryptoVehicleSystem()
    actions = {
        "1": handle_generate_hash,
        "2": handle_generate_keys,
        "3": handle_create_signature,
        "4": handle_verify_signature,
        "5": handle_register_vehicle,
        "6": handle_get_vehicle,
    }

    while True:
        print_menu()
        choice = input("Enter your choice (1-7): ").strip()

        if choice == "7":
            print("\nThank you for using the application!")
            print("Exiting program...")
            break

        action = actions.get(choice)
        if action is None:
            print("\nInvalid Choice! Please select 1 to 7.")
            continue

        action(app)


if __name__ == "__main__":
    main()
