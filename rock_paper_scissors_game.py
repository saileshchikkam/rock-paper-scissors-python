import random
# Rock
rock = ("""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
""")

# Paper
paper = ("""
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
""")

# Scissors
scissors = ("""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
""")
game_images = [rock,paper,scissors]     #follows indexing
u_number = int(input("Enter the number(0=rock,1=paper,2=scissors) : "))
c_number = random.randint(0,2)
print(game_images[c_number])
print(f"computer number is {c_number}")

if u_number >= 0 & u_number <= 2:
    print(game_images[u_number])
    if u_number == c_number:
        print("draw")
    elif c_number == 0 and u_number == 2:
        print("computer wins / you loose")
    elif u_number == 0 and c_number == 2:
        print("You wins / computer loose")
    elif c_number > u_number:
        print("computer wins / you loose")
    elif u_number > c_number:
        print("You wins / computer loose")
else:
    print("The number you have enter is invalid.")





