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
