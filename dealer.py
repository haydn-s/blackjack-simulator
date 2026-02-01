# Import Necessary Packages
import shoe

def __init__(self):
    self.hand = []

def hit(self, inputShoe):
    hitCard = inputShoe.draw_card()
    self.hand.append(hitCard)

    return

def evaluate_hand(self):
    if self.hand.contains(1) and self.hand.contains(10) and len(self.hand) == 2:
        self.replace(1, 11)

    handTotal = sum(self.hand())

    return handTotal

def strategy(self, inputShoe):
    currentTotal = self.evaluate_hand()

    if currentTotal < 17:
        self.hit(inputShoe)
        self.strategy(inputShoe)
    elif currentTotal >= 17 and currentTotal <= 21:
        return currentTotal
    elif currentTotal > 21:
        return False
    
def reset_hand(self):
    self.hand = []

    return