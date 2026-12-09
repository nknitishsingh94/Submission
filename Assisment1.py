import hashlib
import json
from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass
class Voter:
    """Represents a registered voter."""

    voter_id: str
    name: str
    has_voted: bool = False


@dataclass
class Candidate:
    """Represents an election candidate."""

    candidate_id: str
    name: str


class Block:
    """Represents a single block in the voting blockchain."""

    def __init__(
        self,
        index: int,
        timestamp: str,
        transactions: list[dict],
        previous_hash: str,
    ) -> None:
        self.index = index
        self.timestamp = timestamp
        self.transactions = transactions
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self) -> str:
        """Compute the SHA-256 hash of the block contents."""
        block_data = {
            "index": self.index,
            "timestamp": self.timestamp,
            "transactions": self.transactions,
            "previous_hash": self.previous_hash,
        }
        encoded = json.dumps(block_data, sort_keys=True).encode("utf-8")
        return hashlib.sha256(encoded).hexdigest()


class VotingBlockchain:
    """Manages candidates, voters, vote casting, and blockchain validation."""

    GENESIS_PREV_HASH = "0" * 64

    def __init__(self) -> None:
        self.candidates: dict[str, Candidate] = {}
        self.voters: dict[str, Voter] = {}
        self.chain: list[Block] = [self._create_genesis_block()]

    @staticmethod
    def _current_timestamp() -> str:
        return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

    def _create_genesis_block(self) -> Block:
        return Block(
            index=0,
            timestamp=self._current_timestamp(),
            transactions=[],
            previous_hash=self.GENESIS_PREV_HASH,
        )

    def add_candidate(self, candidate_id: str, name: str) -> tuple[bool, str]:
        """Register a new candidate if the ID is unique and inputs are valid."""
        candidate_id = candidate_id.strip()
        name = name.strip()

        if not candidate_id:
            return False, "Candidate ID cannot be empty."
        if not name:
            return False, "Candidate name cannot be empty."
        if candidate_id in self.candidates:
            return False, f"Candidate ID '{candidate_id}' already exists."

        self.candidates[candidate_id] = Candidate(
            candidate_id=candidate_id,
            name=name,
        )
        return True, f"Candidate '{name}' (ID: {candidate_id}) added successfully."

    def add_voter(self, voter_id: str, name: str) -> tuple[bool, str]:
        """Register a new voter if the ID is unique and inputs are valid."""
        voter_id = voter_id.strip()
        name = name.strip()

        if not voter_id:
            return False, "Voter ID cannot be empty."
        if not name:
            return False, "Voter name cannot be empty."
        if voter_id in self.voters:
            return False, f"Voter ID '{voter_id}' already exists."

        self.voters[voter_id] = Voter(
            voter_id=voter_id,
            name=name,
            has_voted=False,
        )
        return True, f"Voter '{name}' (ID: {voter_id}) added successfully."

    def cast_vote(self, voter_id: str, candidate_id: str) -> tuple[bool, str]:
        """Record a vote on a new block after validating voter and candidate."""
        voter_id = voter_id.strip()
        candidate_id = candidate_id.strip()

        if not voter_id or not candidate_id:
            return False, "Voter ID and Candidate ID cannot be empty."

        voter = self.voters.get(voter_id)
        if voter is None:
            return False, f"Voter ID '{voter_id}' is not registered."
        if voter.has_voted:
            return False, f"Voter '{voter.name}' (ID: {voter_id}) has already voted."

        candidate = self.candidates.get(candidate_id)
        if candidate is None:
            return False, f"Candidate ID '{candidate_id}' does not exist."

        timestamp = self._current_timestamp()
        transaction = {
            "voter_id": voter.voter_id,
            "candidate_id": candidate.candidate_id,
            "timestamp": timestamp,
        }

        previous_block = self.chain[-1]
        new_block = Block(
            index=len(self.chain),
            timestamp=timestamp,
            transactions=[transaction],
            previous_hash=previous_block.hash,
        )

        voter.has_voted = True
        self.chain.append(new_block)
        return True, (
            f"Vote cast successfully by '{voter.name}' for '{candidate.name}' "
            f"(recorded in Block #{new_block.index})."
        )

    def validate_chain(self) -> tuple[bool, str]:
        """Verify block indices, hashes, and previous_hash links across the chain."""
        if not self.chain:
            return False, "Blockchain is empty."

        for i, current in enumerate(self.chain):
            if current.index != i:
                return False, f"Invalid block index at position {i}."

            if i == 0 and current.previous_hash != self.GENESIS_PREV_HASH:
                return False, "Genesis block has an invalid previous hash."

            if current.hash != current.calculate_hash():
                return False, f"Block #{i} hash mismatch (data may be tampered)."

            if i > 0 and current.previous_hash != self.chain[i - 1].hash:
                return (
                    False,
                    f"Block #{i} previous hash does not match Block #{i - 1} hash.",
                )

        return True, f"Blockchain is valid ({len(self.chain)} block(s) verified)."

    def print_blockchain(self) -> None:
        """Display every block, its transactions, and its hashes."""
        print("\n========== BLOCKCHAIN CONTENTS ==========")
        for block in self.chain:
            label = " (Genesis Block)" if block.index == 0 else ""
            print(f"\nBlock #{block.index}{label}")
            print(f"  Timestamp     : {block.timestamp}")
            print(f"  Previous Hash : {block.previous_hash}")
            print(f"  Block Hash    : {block.hash}")
            print("  Transactions  :")
            if not block.transactions:
                print("    (None)")
            else:
                for idx, tx in enumerate(block.transactions, start=1):
                    print(
                        f"    {idx}. Voter ID: {tx['voter_id']} -> "
                        f"Candidate ID: {tx['candidate_id']} "
                        f"[{tx['timestamp']}]"
                    )
        print("\n=========================================")


def handle_add_candidate(system: VotingBlockchain) -> None:
    candidate_id = input("Enter Candidate ID: ")
    name = input("Enter Candidate Name: ")
    _, message = system.add_candidate(candidate_id, name)
    print(f"\n{message}")


def handle_add_voter(system: VotingBlockchain) -> None:
    voter_id = input("Enter Voter ID: ")
    name = input("Enter Voter Name: ")
    _, message = system.add_voter(voter_id, name)
    print(f"\n{message}")


def handle_cast_vote(system: VotingBlockchain) -> None:
    if not system.candidates:
        print("\nNo candidates available. Please add candidates first.")
        return
    if not system.voters:
        print("\nNo voters registered. Please add voters first.")
        return

    print("\nAvailable Candidates:")
    for candidate in system.candidates.values():
        print(f"  - ID: {candidate.candidate_id} | Name: {candidate.name}")

    voter_id = input("\nEnter Voter ID: ")
    candidate_id = input("Enter Candidate ID: ")
    _, message = system.cast_vote(voter_id, candidate_id)
    print(f"\n{message}")


def handle_validate_chain(system: VotingBlockchain) -> None:
    is_valid, message = system.validate_chain()
    status = "VALID" if is_valid else "INVALID"
    print(f"\nChain Status: {status} - {message}")


def print_menu() -> None:
    print("\n======================================")
    print(" VOTING MANAGEMENT SYSTEM (BLOCKCHAIN)")
    print("======================================")
    print("1. Add Candidate")
    print("2. Add Voter")
    print("3. Cast Vote")
    print("4. Print Blockchain")
    print("5. Validate Chain")
    print("6. Exit")
    print("======================================")


def main() -> None:
    system = VotingBlockchain()
    actions = {
        "1": handle_add_candidate,
        "2": handle_add_voter,
        "3": handle_cast_vote,
        "4": lambda s: s.print_blockchain(),
        "5": handle_validate_chain,
    }

    while True:
        print_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "6":
            print("\nExiting Voting Management System. Goodbye!")
            break

        action = actions.get(choice)
        if action is None:
            print("\nInvalid choice! Please select a number from 1 to 6.")
            continue

        action(system)


if __name__ == "__main__":
    main()
