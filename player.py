# Import Necessary Packages
import shoe

def __init__(self, startingMoney, playerNumber):
    self.hand = []
    self.money = startingMoney
    self.minimumBet = 10
    self.name = "Player " + str(playerNumber)

def make_bet(self, betAmount):
    if self.money >= betAmount:
        self.money = self.money - betAmount
        return betAmount
    else:
        return False
    
def receive_payout(self, wonHand, winnings):
    if wonHand:
        self.money = self.money + winnings

    return

def hit(self, inputShoe):
    hitCard = inputShoe.draw_card()
    self.hand.append(hitCard)

    return

def evaluate_hand(self):
    handTotal = sum(self.hand())

    return handTotal

def decide_ace(self, aceHigh):
    if aceHigh == True and self.hand.contains(1):
        self.hand.replace(1, 11)
    elif aceHigh == False and self.hand.contains(11):
        self.hand.replace(11, 1)

    return

def reset_hand(self):
    self.hand = []

    return