# Blockchain Assignments

Menu-driven Python console applications for the Blockchain fundamentals assignments.

## Files

1. `voting_blockchain.py` — **Voting Management System on a Simple Blockchain**
   - Entities: `Voter` (`voter_id`, `name`, `has_voted`) and `Candidate` (`candidate_id`, `name`)
   - Menu (loop): Add Candidate, Add Voter, Cast Vote, Print Blockchain, Validate Chain, Exit
   - Validation: prevents duplicate candidate/voter IDs and double-voting

2. `cryptography_vehicle_system.py` — **Cryptography and Blockchain Fundamentals**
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
python cryptography_vehicle_system.py
```
