# Import necessary Packages
import random

# Create the Face Values
FACES = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, "J", "Q", "K"]

# Indicate the Suits
S = FACES
D = FACES
C = FACES
H = FACES

# Create an Array of Suits
SUITS = [S, D, C, H]

def __init__(self):
    # Indicate the Suits
    self.S = FACES
    self.D = FACES
    self.C = FACES
    self.H = FACES

    # Create an Array of Suits
    self.suits = [self.S, self.D, self.C, self.H]

def draw_card(self):
    drawnSuit = random.choice(self.suits)

    if drawnSuit == []:
        self.suits.remove(drawnSuit)
        draw_card()
    else:
        drawnFace = random.choice(drawnSuit)
        drawnCard = str(drawnSuit) + "-" + str(drawnFace)
        drawnSuit.remove(drawnFace)

    return drawnCard

def reset_deck(self):
    self.suits = SUITS
    self.S = FACES
    self.D = FACES
    self.C = FACES
    self.H = FACES

    return

def remove_face_cards(self, removedFace):
    for suit in self.suits:
        suit.remove(removedFace)

    return