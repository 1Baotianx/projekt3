import random
from msvcrt import getwch, kbhit


# läs spelarens val
def player_hand():

    while True:
        key = getwch().lower()
           
        # kolla knapptryck
        if key in ["1", "r"]:
            return "rock"  
        elif key in ["2", "p"]:
            return "scissors"
        elif key in ["3", "s"]:
            return "paper"
        elif key == "q":
            return "q"
        elif key == "n":
            return "n"
        else:
            print("\nFel tangent, försök igen.")



# datorns drag
def game_hand():
    choices = ["rock", "paper", "scissors"]
    return random.choice(choices)

# visa rätt ascii-bild för ett val
def get_ascii(hand):
     
    if hand == "rock":
        return ROCK
    elif hand == "scissors":
        return SCISSORS
    elif hand == "paper":
        return PAPER
   


# visa båda händerna på skärmen
def show_both_hands(player, computer):
   
    print("\nDU:\n")

    if player == "rock":
        print(ROCK)

    elif player == "scissors":
        print(SCISSORS)

    elif player == "paper":
        print(PAPER)
   
   

    print("\nDATOR:\n")

    if computer == "rock":
        print(ROCK)

    elif computer == "scissors":
        print(SCISSORS)

    elif computer == "paper":
        print(PAPER)
   


# räkna ut om spelaren vann, förlorade eller oavgjort
def game_logic(player, computer):
    if player == computer:
        return "draw"
    elif player == "rock" and computer == "scissors":
        return "win"
    elif player == "scissors" and computer == "paper":
        return "win"
    elif player == "paper" and computer == "rock":
        return "win"
   
    else:
        return "loss"


# ascii-bilder för sten, sax och påse
ROCK ="""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""


SCISSORS = """
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""

PAPER = """
     _______
 ---'   ____)____
           ______)
           _______)
          _______)
 ---.__________)'
"""


# startskärm med instruktioner
def show_start_screen():

    print("""
======================================
VÄLKOMMEN TILL STEN SAX PÅSE!
======================================
Välj Sten(1), Sax(2) eller Påse(3)
         
N = Nytt Spel  Q = Avsluta Spelet
======================================
""")

# vänta på en tangent innan nästa runda
def wait_for_key():
    getwch()