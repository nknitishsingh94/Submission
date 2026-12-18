# Blockchain Assignments

Menu-driven Python console applications for the Blockchain fundamentals assignments.

## Files

1. `voting_blockchain.py` — **Voting Management System on a Simple Blockchain**
   - Entities: `Voter` (`voter_id`, `name`, `has_voted`) and `Candidate` (`candidate_id`, `name`)
   - Menu (loop): Add Candidate, Add Voter, Cast Vote, Print Blockchain, Validate Chain, Exit
   - Validation: prevents duplicate candidate/voter IDs and double-voting

2. `Assisment2.py` — **Cryptography and Blockchain Fundamentals**
   - Menu (loop):
     1. Generate SHA-256 Hash
     2. Generate Public-Private Key Pair
     3. Create Digital Signature
     4. Verify Digital Signature
     5. Register Vehicle
     6. Get Vehicle Details
     7. Exit
   - Validation: prevents duplicate vehicle number plates and empty fields

## How to Run

```bash
python voting_blockchain.py
```

```bash
pip install -r requirements.txt  # optional; pure-Python RSA fallback included
python Assisment2.py
```

## Output Screenshots (`Assisment2.py`)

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
