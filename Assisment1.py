import hashlib
import json
from datetime import datetime


class Voter:
    def __init__(self, voter_id, name):
        self.voter_id = voter_id
        self.name = name
        self.has_voted = False


class Candidate:
    def __init__(self, candidate_id, name):
        self.candidate_id = candidate_id
        self.name = name


class Block:
    def __init__(self, index, timestamp, transactions, previous_hash):
        self.index = index
        self.timestamp = timestamp
        self.transactions = transactions
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        block_string = json.dumps(
            {
                "index": self.index,
                "timestamp": self.timestamp,
                "transactions": self.transactions,
                "previous_hash": self.previous_hash,
            },
            sort_keys=True,
        )
        return hashlib.sha256(block_string.encode("utf-8")).hexdigest()


class VotingBlockchain:
    def __init__(self):
        self.voters = {}
        self.candidates = {}
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        return Block(0, timestamp, [], "0" * 64)

    def add_candidate(self, candidate_id, name):
        candidate_id = candidate_id.strip()
        name = name.strip()

        if not candidate_id or not name:
            print("\nError: Candidate ID and Name cannot be empty.")
            return False

        if candidate_id in self.candidates:
            print(f"\nError: Candidate ID '{candidate_id}' already exists.")
            return False

        self.candidates[candidate_id] = Candidate(candidate_id, name)
        print(f"\nCandidate '{name}' (ID: {candidate_id}) added successfully.")
        return True

    def add_voter(self, voter_id, name):
        voter_id = voter_id.strip()
        name = name.strip()

        if not voter_id or not name:
            print("\nError: Voter ID and Name cannot be empty.")
            return False

        if voter_id in self.voters:
            print(f"\nError: Voter ID '{voter_id}' already exists.")
            return False

        self.voters[voter_id] = Voter(voter_id, name)
        print(f"\nVoter '{name}' (ID: {voter_id}) added successfully.")
        return True

    def cast_vote(self, voter_id, candidate_id):
        voter_id = voter_id.strip()
        candidate_id = candidate_id.strip()

        if not voter_id or not candidate_id:
            print("\nError: Voter ID and Candidate ID cannot be empty.")
            return False

        if voter_id not in self.voters:
            print(f"\nError: Voter ID '{voter_id}' is not registered.")
            return False

        voter = self.voters[voter_id]
        if voter.has_voted:
            print(f"\nError: Voter '{voter.name}' (ID: {voter_id}) has already voted.")
            return False

        if candidate_id not in self.candidates:
            print(f"\nError: Candidate ID '{candidate_id}' does not exist.")
            return False

        candidate = self.candidates[candidate_id]
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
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
        print(
            f"\nVote cast successfully: {voter.name} -> {candidate.name} "
            f"(Block #{new_block.index})."
        )
        return True

    def print_blockchain(self):
        print("\n========== BLOCKCHAIN ==========")
        for block in self.chain:
            print(f"\nBlock #{block.index}")
            print(f"Timestamp     : {block.timestamp}")
            print(f"Previous Hash : {block.previous_hash}")
            print(f"Block Hash    : {block.hash}")
            print("Transactions  :")
            if not block.transactions:
                print("  (Genesis Block - No transactions)")
            else:
                for tx in block.transactions:
                    voter_obj = self.voters.get(tx["voter_id"])
                    cand_obj = self.candidates.get(tx["candidate_id"])
                    voter_label = (
                        f"{tx['voter_id']} ({voter_obj.name})"
                        if voter_obj
                        else tx["voter_id"]
                    )
                    cand_label = (
                        f"{tx['candidate_id']} ({cand_obj.name})"
                        if cand_obj
                        else tx["candidate_id"]
                    )
                    print(
                        f"  Voter: {voter_label} -> "
                        f"Candidate: {cand_label} "
                        f"({tx['timestamp']})"
                    )
        print("\n================================")

    def validate_chain(self):
        if not self.chain:
            print("\nBlockchain is INVALID: Chain is empty.")
            return False

        seen_voters = set()

        for i in range(len(self.chain)):
            current = self.chain[i]

            if current.index != i:
                print(f"\nBlockchain is INVALID: Block index mismatch at position {i}.")
                return False

            if i == 0:
                if current.previous_hash != "0" * 64 or current.transactions:
                    print("\nBlockchain is INVALID: Genesis block has been modified.")
                    return False
            else:
                previous = self.chain[i - 1]
                if current.previous_hash != previous.hash:
                    print(
                        f"\nBlockchain is INVALID: Block #{i} previous hash "
                        f"does not match Block #{i - 1} hash."
                    )
                    return False

            if current.hash != current.calculate_hash():
                print(f"\nBlockchain is INVALID: Block #{i} hash is corrupted.")
                return False

            for tx in current.transactions:
                vid = tx.get("voter_id")
                if vid in seen_voters:
                    print(f"\nBlockchain is INVALID: Duplicate vote found for '{vid}'.")
                    return False
                seen_voters.add(vid)

        print(f"\nBlockchain is VALID ({len(self.chain)} blocks verified).")
        return True


def main():
    system = VotingBlockchain()

    while True:
        print("\n======================================")
        print(" VOTING MANAGEMENT SYSTEM (BLOCKCHAIN)")
        print("======================================")
        print("1. Add Candidate (Admin)")
        print("2. Add Voter (Admin)")
        print("3. Cast Vote")
        print("4. Print Blockchain")
        print("5. Validate Chain")
        print("6. Exit")
        print("======================================")

        try:
            choice = input("Enter your choice (1-6): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting program...")
            break

        if choice == "1":
            candidate_id = input("Enter Candidate ID: ")
            name = input("Enter Candidate Name: ")
            system.add_candidate(candidate_id, name)

        elif choice == "2":
            voter_id = input("Enter Voter ID: ")
            name = input("Enter Voter Name: ")
            system.add_voter(voter_id, name)

        elif choice == "3":
            if not system.candidates:
                print("\nError: No candidates available. Add candidates first.")
                continue
            if not system.voters:
                print("\nError: No voters registered. Add voters first.")
                continue

            print("\nAvailable Candidates:")
            for c in system.candidates.values():
                print(f"  ID: {c.candidate_id} | Name: {c.name}")

            voter_id = input("\nEnter Voter ID: ")
            candidate_id = input("Enter Candidate ID: ")
            system.cast_vote(voter_id, candidate_id)

        elif choice == "4":
            system.print_blockchain()

        elif choice == "5":
            system.validate_chain()

        elif choice == "6":
            print("\nExiting Voting Management System. Goodbye!")
            break

        else:
            print("\nInvalid choice! Please enter a number between 1 and 6.")


if __name__ == "__main__":
    main()
