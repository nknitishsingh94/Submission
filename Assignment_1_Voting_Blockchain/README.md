# Assignment 1: Voting Management System on a Simple Blockchain

A menu-driven Python console application for managing candidates, voters, and votes recorded on a simple SHA-256 blockchain.

## Entities

- **Voter**: `voter_id`, `name`, `has_voted`
- **Candidate**: `candidate_id`, `name`

## Menu Options (Loop)

1. Add Candidate
2. Add Voter
3. Cast Vote
4. Print Blockchain
5. Validate Chain
6. Exit

## Input Validation

- No duplicate candidate IDs
- No duplicate voter IDs
- No double-voting (`has_voted`)
- Full blockchain validation (Genesis block, sequential indices, `previous_hash` links, SHA-256 block hashes, and no duplicate voter votes)

## How to Run

```bash
python voting_blockchain.py
```

## Output Screenshots

### 1. Add Candidate & Duplicate Candidate Validation
![Add Candidate](Screenshots/01_add_candidate.png)

### 2. Add Voter & Duplicate Voter Validation
![Add Voter](Screenshots/02_add_voter.png)

### 3. Cast Vote & Double-Voting Validation
![Cast Vote and Double Vote](Screenshots/03_cast_vote_and_double_vote.png)

### 4. Print Blockchain Contents
![Print Blockchain](Screenshots/04_print_blockchain.png)

### 5. Validate Chain
![Validate Chain](Screenshots/05_validate_chain.png)
