# Blackjack Simulator
## Description
This project is a dynamic blackjack simulator to exploit randomness and strategies for the game. The stack is designed to accomodate different styles of play found at different casinos, such as dealer stand rules and number of decks in play.

The goal of this project is to ultimately generate training data for reinforcement learning (RL) applications. By simulating randomness and recording all decision points made in the game, an RL model can utilize this data to develop precise strategies.

## Stack
The following stack design is used for this project:
- Python (backend)
- React (frontend GUI)
- PostgresQL (database logging)

## Architecture
This project uses object oriented programming (OOP) to define player, dealer, and deck operations used in a simulation.

## Operational Workflow
The following sequence is followed when running this program:
1) The user enters parameters for the game, including the following fields: number of decks, number of players, dealer rules, number of hands played, number of simultaneous games played.
2) The backend will create a game condition setting pertaining to the fields specified by the user.
3) The backend will process the number of simulations, specified by the user, of the desired game conditions.
4) The results of each hand, associated to the table in which it was played, are logged to the database.
5) All game metadata is logged, allowing for full metrics of the game to be analyzed via SQL queries later.
