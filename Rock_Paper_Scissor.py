"""
working of Rock Paper Scissor game
1- input from user(Rock, Paper, Scissor)
2- Computer will randomly select one option from Rock, Paper, Scissor
3- Results will be declared as per the game rules

"""



import random

item_list = ["Rock", "Paper", "Scissor"]
user_choice = input("Enter your choice (Rock, Paper, Scissor): ")
computer_choice = random.choice(item_list)

print(f"Computer chose: {computer_choice}") 
print(f"user chose: {user_choice}") 

if user_choice == computer_choice:
    print("It's a tie!")
elif user_choice =="Rock":
    if computer_choice == "Paper":
        print("Computer wins! Paper covers Rock.")
    else:
        print("User wins! Rock crushes Scissor.")
elif user_choice== "Paper":
    if computer_choice == "Scissor":
        print("Computer wins! Scissor cuts Paper.")
    else:
        print("User wins! Paper covers Rock.")
elif user_choice == "Scissor":
    if computer_choice == "Rock":
        print("Computer wins! Rock crushes Scissor.")
    else:
        print("User wins! Scissor cuts Paper.")
else:
    print("Invalid input! Please choose Rock, Paper, or Scissor.")


# l =[1,3,{"a":2,"b":4}, [5,6,[7,8,{"c":9}]]]

# def flate(arr,newrr=None):
#     if newrr is None:
#         newrr = []
#     for i in arr:
#         if type(i) == list:
#             flate(i,newrr)

#         elif type(i) == dict:
#                     flate(i.values(),newrr)
#         else:
#             newrr.append(i)
#     return newrr


# print(flate(l))