
##### created code to give 3 inputs #### by while,if,break
My_name = input("plz give name: ")
attempts = 1
while My_name != "sura":
    print("wrong name")
    My_name = input("plz try again: ")
    attempts = attempts+1
    if attempts==3:
        print("you have reacheed max atmps")
        break
else:
    print("Thank you for Giveng your name ")

    #while loop
i = 1
while i<=10:
    print(i)
    if i == 6:
        break
    i+=1
# while loop continue
i = 0
while i<=10:
    i+=1
    if i == 6:
        continue
    print(i)