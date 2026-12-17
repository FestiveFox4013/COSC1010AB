import random

def play_lockpick_game(pins=3, max_number=9, max_attempts_per_pin=8):
    print("=== LOCKPICK NUMBER GAME ===")
    print(f"Pick the right number (1-{max_number}) for each of the {pins} pins.")
    print("Clues: 'Too low', 'Too high', or 'Click!' (within 5 of the target).")
    print("Commands: type 'hint' for a range clue or 'quit' to drop your pick.\n")

    for pin in range(1, pins + 1):
        target = random.randint(1, max_number)
        low_bound = 1
        high_bound = max_number
        attempts_left = max_attempts_per_pin
        unlocked = False

        print(f"--- Pin {pin} of {pins} ({attempts_left} tries) ---")

        while attempts_left > 0:
            raw_input = input("Enter guess(es) or command: ").strip().lower()
            if not raw_input:
                print("Input cannot be blank. Enter a number or command.")
                continue

            if raw_input in ("quit", "q"):
                print("\nYou pulled the pick out. Lock reset.")
                return

            if raw_input in ("hint", "h"):
                print(f"Tension clue: target is between {low_bound} and {high_bound}.")
                continue

            tokens = raw_input.split()
            for token in tokens:
                if attempts_left <= 0:
                    break

                clean_token = token.strip()
                if not clean_token.isdigit():
                    print(f"Skipping '{clean_token}' — enter whole numbers (1-{max_number}).")
                    continue

                guess = int(clean_token)
                if guess < 1 or guess > max_number:
                    print(f"Skipping {guess} — stay between 1 and {max_number}.")
                    continue

                attempts_left -= 1

                if guess == target:
                    print("CLICK! Pin set!\n")
                    unlocked = True
                    break

                diff = abs(target - guess)
                if guess < target:
                    low_bound = max(low_bound, guess + 1)
                else:
                    high_bound = min(high_bound, guess - 1)

                if diff <= 5:
                    direction = "higher" if target > guess else "lower"
                    print(f"Click... close! Try slightly {direction}. ({attempts_left} tries left)")
                elif guess > target:
                    print(f"Too high! ({attempts_left} tries left)")
                else:
                    print(f"Too low! ({attempts_left} tries left)")

            if unlocked:
                break

        if not unlocked:
            print(f"\n{'LOCKED OUT!'.upper()} Your pick slipped! Pin {pin} was {target}.")
            return

    print("CLICK! CLICK! CLICK! The lock springs open—you win!")


if __name__ == "__main__":
    while True:
        play_lockpick_game()
        again = input("\nTry another lock? (y/n): ").strip().lower()
        if again not in ("y", "yes"):
            print("Putting the lockpicks away.")
            break
