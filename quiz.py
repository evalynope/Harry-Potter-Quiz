def get_answers():
    valid_answers = ["a", "b", "c", "d"]
    while True:
        answer = input("> ").strip().lower()
        if answer in valid_answers:
            return answer
        print("Not a valid answer. Please enter [A], [B], [C], or [D].")


def personality_score():

    slytherin_score = 0 
    gryffindor_score = 0 
    hufflepuff_score = 0 
    ravenclaw_score = 0

    answers = []

    #Question 1 
    print("1. The classic question: which element do you relate to most?")
    print("A. Fire")
    print("B. Ether")
    print("C. Water")
    print("D. Earth")

    answer = get_answers()
    answers.append(answer) 
    if answer == "a":
        gryffindor_score += 1
    elif answer == "b":
        ravenclaw_score += 1
    elif answer == "c":
        slytherin_score += 1
    elif answer == "d":
        hufflepuff_score += 1
    else:
        print("Not a valid answer. Please enter [A], [B], [C], or [D].")

    #2

    print("2. Now for a little twist: which wand would choose you at Olivander's?")
    print("A. Beech, 12 and half inches, dragon heartstring core")
    print("B. Holly, 11 and a half inches, Phoenix tail feather core")
    print("C. Ash, 11 inches, Unicorn hair core")
    print("D. Black Walnut, 13 inches, dragon heartstring core ")
    answer = get_answers()
    answers.append(answer) 
    if answer == "a":
        slytherin_score += 1
    elif answer == "b":
        gryffindor_score += 1
    elif answer == "c":
        hufflepuff_score += 1
    elif answer == "d":
        ravenclaw_score += 1
    else:
        print("Not a valid answer. Please enter [A], [B], [C], or [D].")

    #3

    print("3. It's Saturday at Hogwarts. Where can you be found?")
    print("A. In the dungeons, practicing restricted magic with a few trusted friends.")
    print("B. In a comfy chair in the library, buried in parchment, doing research for an extra credit in charms.")
    print("C. At the Quidditch pitch, watching the new team tryouts with friends.")
    print("D. Taking a walk through the grounds with a friend, talking about endangered magical creatures and sketching special magical plant species.")
    answer = get_answers()
    answers.append(answer) 
    if answer == "a":
        slytherin_score += 1
    elif answer == "b":
        ravenclaw_score += 1
    elif answer == "c":
        gryffindor_score += 1
    elif answer == "d":
        hufflepuff_score += 1
    else:
        print("Not a valid answer. Please enter [A], [B], [C], or [D].")

    #4

    print("4. Your career evaluations are coming up at Hogwarts. What are you hoping to be in the Wizarding World?")
    print("A. Healer")
    print("B. Wandmaker")
    print("C. Auror")
    print("D. Obliviator")
    answer = get_answers()
    answers.append(answer) 
    if answer == "a":
        hufflepuff_score += 1
    elif answer == "b":
        ravenclaw_score += 1
    elif answer == "c":
        gryffindor_score += 1
    elif answer == "d":
        slytherin_score += 1
    else:
        print("Not a valid answer. Please enter [A], [B], [C], or [D].")

    #5

    print("5. Trust your instincts on this one: your arch nemesis trips you in the hallway and shoots you a glare. What kind of spell do you respond with?")
    print("A. A charm")
    print("B. A jinx or hex")
    print("C. A transfiguration spell")
    print("D. I wouldn't respond with magic!")
    answer = get_answers()
    answers.append(answer) 
    if answer == "a":
        ravenclaw_score += 1
    elif answer == "b":
        slytherin_score += 1
    elif answer == "c":
        gryffindor_score+= 1
    elif answer == "d":
        hufflepuff_score += 1
    else:
        print("Not a valid answer. Please enter [A], [B], [C], or [D].")

    #6

    print("6. Be real: which description would your friends most likely use to describe you?")
    print("A. A natural achiever with a die-hard attitude. Perhaps a little impulsive.")
    print("B. Perceptive, eclectic and skilled at observing with a strong creative streak.    ")
    print("C. Wry, witty and the friend people go to when they need something, because you'll have it. ")
    print("D. Happy to be invited, just, and always working toward your goals. ")
    answer = get_answers()
    answers.append(answer) 
    if answer == "a":
        gryffindor_score += 1
    elif answer == "b":
        ravenclaw_score += 1
    elif answer == "c":
        slytherin_score += 1
    elif answer == "d":
        hufflepuff_score += 1
    else:
        print("Not a valid answer. Please enter [A], [B], [C], or [D].")


 #7

    print("7. Tough one: your best friend is being bullied. What do you do?")
    print("A. Go with them for moral support to talk to the bully and set the record straight.")
    print("B. Formulate a brilliant plan to anonymously humiliate the bully. ")
    print("C. Offer your friend a cup of tea and tell them you'll help them make peace with the bully. ")
    print("D. Challenge them to a duel and work things out through confrontation.")
    answer = get_answers()
    answers.append(answer) 
    if answer == "a":
        gryffindor_score += 1
    elif answer == "b":
        ravenclaw_score  += 1
    elif answer == "c":
        hufflepuff_score += 1
    elif answer == "d":
        slytherin_score += 1
    else:
        print("Not a valid answer. Please enter [A], [B], [C], or [D].")


    #8

    print("8. Last one! While you might admire each of these people, which witch or wizard do you relate to on a personal level?")
    print("A. Sirius Black ")
    print("B. Nymphadora Tonks")
    print("C. Luna Lovegood ")
    print("D. Severus Snape")
    answer = get_answers()
    answers.append(answer) 
    if answer == "a":
        gryffindor_score += 1
    elif answer == "b":
        hufflepuff_score  += 1
    elif answer == "c":
        ravenclaw_score += 1
    elif answer == "d":
        slytherin_score += 1
    else:
        print("Not a valid answer. Please enter [A], [B], [C], or [D].")

    scores = {
            "Gryffindor": gryffindor_score,
            "Hufflepuff": hufflepuff_score,
            "Ravenclaw" : ravenclaw_score,
            "Slytherin" : slytherin_score
            }
        


    print("...Sorting Hat is thinking...")
    house = max(scores, key= scores.get)
    print(f"You belong in {house}!!")

    return house , answers

def main():

    print("Welcome to the Hogwarts House Quiz! \nSelect from [a, b, c, or d] to answer. \nAnswer honestly to reveal the Sorting Hat's choice!")

    username = input("What is your name?")   
   
    house, answers = personality_score() 

    filename = f"{username}.txt" 
    with open(filename, 'w') as f:
        f.write(f"Name: {username} \n")
        f.write(f"House: {house}\n") 

    print(f"{filename} created with your house: {house}")

    

if __name__ == '__main__': 
    main()