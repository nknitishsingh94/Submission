# Voting Management System on a Simple Blockchain

A menu-driven Python console application for managing candidates, voters, and votes recorded on a simple SHA-256 blockchain.

## Features

- **Entities**:
  - `Voter`: `voter_id`, `name`, `has_voted`
  - `Candidate`: `candidate_id`, `name`
- **Menu Options (Loop)**:
  1. Add Candidate
  2. Add Voter
  3. Cast Vote
  4. Print Blockchain
  5. Validate Chain
  6. Exit
- **Input Validation**:
  - Prevents duplicate candidate IDs
  - Prevents duplicate voter IDs
  - Prevents double-voting (`has_voted`)
  - Validates block hashes, `previous_hash` links, and chain integrity

## How to Run

```bash
python voting_blockchain.py
```
