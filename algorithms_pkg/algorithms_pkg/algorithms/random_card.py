import random

# Deck creation
def build_deck():
    suits = ["hearts", "diamonds", "clubs", "spades"]
    ranks = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
    return [f"{rank} of {suit}" for suit in suits for rank in ranks]

# Shuffle
def fisher_yates_shuffle(deck):
    deck = deck.copy()
    n = len(deck)
    for i in range(n - 1, 0, -1):
        j = random.randint(0, i)
        deck[i], deck[j] = deck[j], deck[i]
    return deck


def run():
    deck = build_deck()
    print("shuffling the deck...\n")
    shuffled = fisher_yates_shuffle(deck)

    print("shuffled deck order:\n")
    for card in shuffled:
        print(card)


if __name__ == "__main__":
    run()