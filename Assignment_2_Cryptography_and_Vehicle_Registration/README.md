# Assignment 2: Cryptography and Blockchain Fundamentals

A menu-driven Python console application demonstrating SHA-256 hashing, RSA digital signatures, and a Vehicle Registration System.

## Menu Options (Loop)

1. Generate SHA-256 Hash
2. Generate Public-Private Key Pair
3. Create Digital Signature
4. Verify Digital Signature
5. Register Vehicle
6. Get Vehicle Details
7. Exit

## Input Validation

- Rejects empty messages, empty number plates, empty owner names, and empty models
- Prevents duplicate vehicle number plates (case-insensitive & whitespace-normalized)
- Displays clear error messages when a vehicle is not found or keys/signatures are missing

## How to Run

```bash
pip install -r requirements.txt  # optional; built-in pure-Python RSA fallback included
python Assisment2.py
```

## Output Screenshots

### 1. SHA-256 Hash Output
![SHA-256 Hash Output](Screenshots/01_sha256_hash.png)

### 2. Public–Private Key Pair Generation
![Key Pair Generation](Screenshots/02_key_generation.png)

### 3. Digital Signature Creation
![Create Digital Signature](Screenshots/03_digital_signature.png)

### 4. Digital Signature Verification (Valid)
![Verify Signature Valid](Screenshots/04_verify_valid.png)

### 5. Digital Signature Verification (Invalid)
![Verify Signature Invalid](Screenshots/05_verify_invalid.png)

### 6. Register Vehicle
![Register Vehicle](Screenshots/06_register_vehicle.png)

### 7. Fetch Vehicle Details
![Fetch Vehicle Details](Screenshots/07_get_vehicle.png)

### 8. Duplicate Number Plate Error
![Duplicate Plate Error](Screenshots/08_duplicate_plate_error.png)
