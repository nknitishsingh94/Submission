# Blockchain Assignments Submission

This repository contains two separate menu-driven Python console projects organized into dedicated folders.

## Repository Structure

```text
├── Assignment_1_Voting_Blockchain/
│   ├── README.md
│   ├── voting_blockchain.py
│   └── Screenshots/
└── Assignment_2_Cryptography_and_Vehicle_Registration/
    ├── README.md
    ├── Assisment2.py
    ├── requirements.txt
    └── Screenshots/
```

---

## Project 1: Voting Management System on a Simple Blockchain

Folder: [`Assignment_1_Voting_Blockchain/`](Assignment_1_Voting_Blockchain/)

- **File**: [`voting_blockchain.py`](Assignment_1_Voting_Blockchain/voting_blockchain.py)
- **Entities**: `Voter` (`voter_id`, `name`, `has_voted`) and `Candidate` (`candidate_id`, `name`)
- **Features**: Add Candidate, Add Voter, Cast Vote, Print Blockchain, Validate Chain, Exit
- **Validation**: No duplicate voter IDs, no duplicate candidate IDs, no double-voting, and full chain integrity checks

**Run Project 1:**

```bash
cd Assignment_1_Voting_Blockchain
python voting_blockchain.py
```

### Project 1 Output Screenshots (`voting_blockchain.py`)

#### 1. Add Candidate & Duplicate Validation
![Add Candidate](Assignment_1_Voting_Blockchain/Screenshots/01_add_candidate.png)

#### 2. Add Voter & Duplicate Validation
![Add Voter](Assignment_1_Voting_Blockchain/Screenshots/02_add_voter.png)

#### 3. Cast Vote & Double-Voting Validation
![Cast Vote and Double Vote](Assignment_1_Voting_Blockchain/Screenshots/03_cast_vote_and_double_vote.png)

#### 4. Print Blockchain Contents
![Print Blockchain](Assignment_1_Voting_Blockchain/Screenshots/04_print_blockchain.png)

#### 5. Validate Chain
![Validate Chain](Assignment_1_Voting_Blockchain/Screenshots/05_validate_chain.png)

---

## Project 2: Cryptography and Blockchain Fundamentals

Folder: [`Assignment_2_Cryptography_and_Vehicle_Registration/`](Assignment_2_Cryptography_and_Vehicle_Registration/)

- **File**: [`Assisment2.py`](Assignment_2_Cryptography_and_Vehicle_Registration/Assisment2.py)
- **Features**:
  1. SHA-256 Hashing
  2. RSA Public–Private Key Pair Generation
  3. Digital Signature Creation & Verification (valid & invalid detection)
  4. Vehicle Registration & Lookup (no duplicate number plates)

**Run Project 2:**

```bash
cd Assignment_2_Cryptography_and_Vehicle_Registration
pip install -r requirements.txt  # optional; pure-Python RSA fallback included
python Assisment2.py
```

### Project 2 Output Screenshots (`Assisment2.py`)

#### 1. SHA-256 Hash Output
![SHA-256 Hash Output](Assignment_2_Cryptography_and_Vehicle_Registration/Screenshots/01_sha256_hash.png)

#### 2. Public–Private Key Pair Generation
![Key Pair Generation](Assignment_2_Cryptography_and_Vehicle_Registration/Screenshots/02_key_generation.png)

#### 3. Digital Signature Creation
![Create Digital Signature](Assignment_2_Cryptography_and_Vehicle_Registration/Screenshots/03_digital_signature.png)

#### 4. Digital Signature Verification (Valid)
![Verify Signature Valid](Assignment_2_Cryptography_and_Vehicle_Registration/Screenshots/04_verify_valid.png)

#### 5. Digital Signature Verification (Invalid)
![Verify Signature Invalid](Assignment_2_Cryptography_and_Vehicle_Registration/Screenshots/05_verify_invalid.png)

#### 6. Register Vehicle
![Register Vehicle](Assignment_2_Cryptography_and_Vehicle_Registration/Screenshots/06_register_vehicle.png)

#### 7. Fetch Vehicle Details
![Fetch Vehicle Details](Assignment_2_Cryptography_and_Vehicle_Registration/Screenshots/07_get_vehicle.png)

#### 8. Duplicate Number Plate Error
![Duplicate Plate Error](Assignment_2_Cryptography_and_Vehicle_Registration/Screenshots/08_duplicate_plate_error.png)
