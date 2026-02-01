# Import necessary Packages
import deck
import random

def __init__(self):
    self.shoe = []
    self.numDecksInShoe = 0

# Create a Shoe of Decks
def create_shoe(self, numDecks):
    self.numDecksInShoe = numDecks

    for i in range(self.numDecksInShoe):
        self.shoe.append(deck)

    return

def draw_card(self):
    drawnDeck = random.choice(self.shoe)

    if drawnDeck.suits == []:
        self.shoe.remove(drawnDeck)
        draw_card()
    else:
        drawnCard = drawnDeck.draw_card()

    return drawnCard

def reset_shoe(self):
    for deck in self.shoe:
        deck.reset_deck()

    return

def remove_face_cards(self, removedFace):
    for deck in self.shoe:
        deck.remove_face_cards(removedFace)

    return