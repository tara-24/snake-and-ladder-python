import random
# Snake and Ladder Game (2 Players)
# Language: Python
# Beginner-friendly project


print("🐍 Welcome to Snake and Ladder Game 🎲")
# Snakes and ladders

snakes_and_ladders = {
    2: 38,    # ladder (early!)
    7: 14,    # ladder
    16: 6,    # snake
    18: 30,   # ladder
    25: 5,    # snake
    40: 3,    # BIG snake
    50: 90    # BIG ladder
}


# Starting positions
player1 = 0
player2 = 0
current_player = 1

while True:

    # Player 1 turn
    if current_player == 1:
        input("Player 1, press Enter to roll the dice 🎲")
        dice = random.randint(1, 6)
        print("Player 1 rolled:", dice)

        player1 += dice

        if player1 in snakes_and_ladders:
            print("🐍🪜 Oops! Move from", player1, "to", snakes_and_ladders[player1])
            player1 = snakes_and_ladders[player1]

        print("Player 1 position:", player1)
        current_player = 2

    # Player 2 turn
    else:
        input("Player 2, press Enter to roll the dice 🎲")
        dice = random.randint(1, 6)
        print("Player 2 rolled:", dice)

        player2 += dice

        if player2 in snakes_and_ladders:
            print("🐍🪜 Oops! Move from", player2, "to", snakes_and_ladders[player2])
            player2 = snakes_and_ladders[player2]

        print("Player 2 position:", player2)
        current_player = 1

    # ✅ WINNER CHECK (INSIDE LOOP)
    if player1 >= 100:
        print("\n🎉 Player 1 wins the game!")
        break

    if player2 >= 100:
        print("\n🎉 Player 2 wins the game!")
        break


