from random import randrange
import matplotlib.pyplot as plt
import random

def flipCoin():
    tails = 0
    heads = 0
    for i in range(100):
        if randrange(0, 2) == 0:
            tails += 1
        else:
            heads += 1

    titles = ['Tails', 'Heads']
    counts = [tails, heads]
    plt.bar(titles, counts)
    plt.show()


def dieRoll():
    roll = []
    for i in range(60):
        roll.append(randrange(1, 7))

    frequencies = {}
    for i in range(1, 7):
        frequencies[i] = roll.count(i)

    plt.bar(frequencies.keys(), frequencies.values())
    plt.show()

def drawCards():
    cards = []
    def addCard(card):
        for i in range(26):
            cards.append(card)

    addCard("Red")
    addCard("Black")
    random.shuffle(cards)

    red = 0
    black = 0
    for i in range(20):
        print(cards[i])
        if cards[i] == "Red":
            red += 1
        else:
            black += 1

    colors = ['Red', 'Black']
    counts = [red, black]
    plt.bar(colors, counts)
    plt.show()

def heads():
    both = 0
    single = 0
    for i in range(50):
        flip_one = randrange(0, 2)
        flip_two = randrange(0, 2)

        if flip_one == 1 and flip_two == 1:
            both += 1
        elif flip_one == 1 or flip_two == 1:
            single += 1

    titles = ['Both Heads', 'One Head']
    counts = [both, single]
    plt.bar(titles, counts)
    plt.show()

selection = input("Pick an option\n\n1. Flip a coin \n\n2. Show die roll results\n\n3. Draw cards\n\n4. Probability plot\n\n> ")
match selection:
    case "1":
        flipCoin()
    case "2":
        dieRoll()
    case "3":
        drawCards()
    case "4":
        heads()
    case _:
        print("Invalid option")