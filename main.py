from function import create_deck,division,total,drew
deck = create_deck()
player,computer = division(deck)
print("\n""=== Blackjack ===")


while True:
    total_player = total(player)
    print(f"Your hand: {player} | Total: {total_player}")
    d_s = input("Draw or stand? [d/s]: ").lower()
    if d_s == "d":
        new = drew(deck)
        player+=new
        print(f"You drew :{new}")
    elif d_s=="s":
        break
while True:
    total_computer = total(computer)
    print(f"computer hand: {computer} | Total: {total_computer}")
    if total_computer<17:
        new = drew(deck)
        computer+=new
        print(f"computer drew :{new}")
    else:
        break
if total_player <= 21 and total_player > total_computer:
    print("win player")
elif total_computer <=21 and total_computer> total_player:
    print("win computer")
elif total_computer> 21:
    print("win player")
elif total_player>21:
    print("win computer")
else:
    print("draw")






