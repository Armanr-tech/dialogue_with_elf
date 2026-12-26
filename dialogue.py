print('You come back to your house from work and see that an elf now lives there.')
print('You: What in the world... Why are you here?!')
print('Elf: Nothing. Squatting, probably.')
print(' How would you like to respond?')
a = 'So are you gonna live with me?'
b ='Why would you live here?'
c = 'Are you planning to move out?'
print("1 = So are you gonna live with me?")
print("2 = Why would you live here?")
print("3 = Are you planning to move out?")
choice = input('Your choice (hit a number 1 through 3, then enter): ').strip()
if choice == '1':
    print(a)
    print("Elf: If you haven't noticed, I have always lived with you. You probably heard some strange noises at night, or had things disappear all of a sudden.")
    print("You: What do you mean?")
    print("Elf: Like when you dropped that pen, then looked everywhere, and didn't find it. Well, here it is. (shows the pen). Also, all the socks you mysteriously lost, so that you had only one sock from the pair left (shows the socks).")

    print("4 = Why? I hate you! How come I didn't notice you?")
    print("5 = That's some sense of humor, I suppose. How did I not notice you? Do you become invisible?")
    choice = input('What will you say next? Hit a number (4 or 5), then enter: ').strip()
    if choice == '4':
        print("Elf: Sucks to be you, I guess. There's no way to exorcise me. And yes, I do become invisible. (becomes invisible, and then your house starts crumbling)")
        print("You: Uh-oh. Apparently I'm helpless!")
        print('You lost. GAME OVER')
    elif choice == '5':
        print("Elf: I do.")
        print("You: Is it possible to get you out of here?")
        print("Elf: I doubt it. I don't think any spell will kick me out.")
        print("You recall a spell said to work against annoying elves.")
        print("The spells:")
        print("6 = Nagadam fresseli")
        print("7 = Giarol suhan")
        choice = input("Enter the spell (number): ").strip()
        if choice == '6':
            print("Elf: Oh no! I am being exorcised! (elf disappears forever)")
            print("YOU WON!")
        elif choice == '7':
            print("Sorry, this spell doesn't work, and the elf now thinks you made a fool of yourself. GAME OVER")

elif choice == '2':
    print(b)
    print("Elf: I like this house.")
    print("You: Do you have somewhere else to live?")
    print("Elf: I live anywhere. The entire world is my home. But it was amusing to see your reaction when I stole your socks, one from a pair, or when you couldn't find that pen you dropped on the floor because I stole it.")
    print("4 = Why? I hate you! How come I didn't notice you?")
    print("5 = That's some sense of humor, I suppose. How did I not notice you? Do you become invisible?")
    choice = input('What will you say next? Hit a number (4 or 5), then enter: ').strip()
    if choice == '4':
        print("Elf: OK. But there's no way to exorcise me. And yes, I do become invisible. (becomes invisible, and then your house starts crumbling)")
        print("You: Uh-oh. Apparently I'm helpless!")
        print('You lost. GAME OVER')
    elif choice == '5':
        print("Elf: I do.")
        print("You: Is it possible to get you out of here?")
        print("Elf: I doubt it. I don't think any spell will kick me out.")
        print("You recall a spell said to work against annoying elves.")
        print("The spells:")
        print("8 = Skranne furnit")
        print("9 = Hic domus non sufficit")
        choice = input("Enter the spell (number): ").strip()
        if choice == '8':
            print("Elf: Oh no! I am being exorcised! (elf disappears forever)")
            print("YOU WON!")
        elif choice == '9':
            print("Sorry, this spell doesn't work, and the elf now thinks you made a fool of yourself. GAME OVER")

elif choice == '3':
    print(c)
    print("Elf: No. Why would I? I've stayed here for a whole year, and you said nothing. Probably because I can become invisible.")
    print("You: What it you who stole my socks? And the pen I once dropped on the floor and couldn't find anywhere?")
    print("Elf: Yep, that was me.")
    print("You: How can I get you out?")
    print("Elf: Unfortunately, there is no way to do that. No matter how hard you try, I will always return in the blink of an eye if I want to. There isn't even a single spell that would drive me out once and for all.")
    print("You recall a spell said to work against annoying elves.")
    print("The spells:")
    print("10 = Vintre stron")
    print("11 = Wotteg")
    choice = input("Enter the spell (number): ").strip()
    if choice == '10':
        print("Elf: Oh no! I am being exorcised! (elf disappears)")
        print('YOU WON!')
    elif choice == '11':
        print("Sorry, this spell doesn't work, and the elf now thinks you made a fool of yourself. GAME OVER")

else:
    print('You entered an invalid option. The elf ran away, and now you have to find him again. GAME OVER')
