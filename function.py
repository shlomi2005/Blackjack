import random
def create_deck():
    deck = []
    for i in (["h","d","c","h"]):
        for j in range(2,11):
            deck.append([i,j])
    for g in ["J","Q","K"]:
        for i in (["h","d","c","h"]):
            deck.append([i,g])
    for a in (["h","d","c","h"]):
        deck.append([a,"A"])
    for _ in range(1000):
        deck.append(deck.pop(random.randint(0,51)))
    return deck


def division(deck):
    player = []
    computer = []
    player.append(deck.pop())
    player.append(deck.pop())
    computer.append(deck.pop())
    computer.append(deck.pop())
    return player , computer

def total(hand):
    total_ = 0
    for h in hand:
        if h[1] not in ["J","Q","K","A"]:
            total_  += h[1]
        if h[1] in ["J","Q","K"]:
            total_ += 10
        if h[1]=="A":
            if total_+11>21:
                total_+=1
            else:
                total_+=11
    return total_

def drew(deck):
    d = []
    d.append(deck.pop())
    return d


