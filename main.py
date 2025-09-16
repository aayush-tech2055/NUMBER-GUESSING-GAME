# first take two inputs from the user one upper bound and one lower bound
print("HEY YOU ARE PLAYING A NUMBER GUESSING GAME")
def game():
    print("kindly choose your upper bound and lower bound")

    lower_bound=int(input("enter lower bound:"))
    higher_bound= int(input("enter higher bound:"))

    import random

    computer_choice= random.randint(lower_bound,higher_bound)#random number choosen by computer 


    for i in range(lower_bound,higher_bound):
        user_choice= int(input("enter your Guess:"))
        if(user_choice==computer_choice):
            print("CONGRATULATIONS CORRECT GUESS")
            break
        elif(user_choice>= computer_choice-5 and user_choice<computer_choice):
            print("YOU ARE CLOSE GUESS A NUMBER LITTLE HIGHER THAN THAT")
        elif(user_choice<computer_choice-5):
            print("GUESS A NUMBER HIGHER THAN THAT")
        
        elif(user_choice<=computer_choice+5 and user_choice>computer_choice):
            print("YOU ARE CLOSE GUESS A NUMBER LITTLE LOWER THAN THAT")
        
        elif(user_choice>computer_choice+5):
            print("GUESS A NUMBER LOWER THAN THAT")


            



game()




    



