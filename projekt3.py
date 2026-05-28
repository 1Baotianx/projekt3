import os
from moduler import player_hand, game_hand, game_logic, show_both_hands, show_start_screen, wait_for_key

# räkna resultat
wins = 0
losses = 0
draws = 0
rounds = 0


playing = True

os.system('cls')

while playing:

    os.system('cls')

    # visa startskärm
    show_start_screen()

    # läs spelarens val
    player_choice = player_hand()

    if player_choice == "q":
        break

    if player_choice == "n":
        wins = 0
        losses = 0
        draws = 0
        rounds = 0
        continue

    # datorns val
    computer_choice = game_hand()

    os.system("cls")
   
    # visa valen
    show_both_hands(player_choice, computer_choice)

    result = game_logic(player_choice, computer_choice)

    rounds += 1

    if result == "win":
        wins += 1
        print("\nDu VANN!")

    elif result == "loss":
        losses += 1
        print("\nDU FÖRLORADE!")

    else:
        draws += 1
        print("\nOAVGJORT")


    print("""
======================================
VINSTER: """ + str(wins) + """
FÖRLUSTER: """ + str(losses) + """
OAVGJORDA: """ + str(draws) + """
RUNDOR: """ + str(rounds) + """
======================================
""")

    print("Tryck på en tangent för att starta nästa runda. ")
    wait_for_key()

print("\nTack för att du spelade!")