# Import necessary Packages
import csv as cwriter

# Define Global Variables
MAX_PLAYERS = 6

# Collect Information for Setup (ADD ERROR HANDLING FOR ALL CASES, MINIMUM MUST BE 1 FOR EACH, MAX FOR PLAYERS AND DECKS MUST BE 6)
numPlayers = int(input("How many players would you like (up to 6)? "))
numRounds = int(input("How many rounds per table would you like? "))
numDecksInShoe = int(input("How many decks would you like in the shoe (up to 6)? "))
numSimulationsTables = int(input("How many simulation tables would you like to run (on order of magnitude)? "))

# Create CSV File as Output
HEADER_ROW = ["Number of Rounds", "Number of Decks in Shoe", "Number of Players"]

FILL=0 # ADD CSV WRITING CAPABILITIES

# Create the Arrays for each Game Scenario and Append them to the CSV Output
for n in range(numSimulationsTables):
    for deck in range(numDecksInShoe):
        for round in range(numRounds):
            for player in range(numPlayers):
                tableRecord = [round + 1, deck + 1, player + 1]
                print(tableRecord) # for debugging only