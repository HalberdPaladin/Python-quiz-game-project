# first we need to know if they will play the game or not

start = input('Do you want to start the quizz? ')

# if the want to play then the game will begin

if start == "yes":
    print('The quizz will begin now.')

    # You can put as many questions as you want in here just like the example below

    Q1 = input("What is the name of world's highest tower? ")
    if Q1 == "Burj Khalifa":
        print("Correct answer")

    else:
        print("wrong")

# to keep it simple if they say anything other than no to the very first question then we will print something

else:
    print("invalid input")