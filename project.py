import random 
from tabulate import tabulate

strategies1 = ["Always Cooperate", "Always Defect", "Random"]
strategies2 = ["Always Cooperate", "Always Defect", "Tit For Tat", "Random", "Grudger"]
rules = [
    {"Always Cooperate": "This strategy always cooperates, regardless of the opponent's previous move."},
    {"Always Defect": "This strategy always defects, regardless of the opponent's previous move."},
    {"Tit for tat": "This strategy starts by cooperating and then mimics the opponent's previous move in subsequent rounds."},
    {"Random": "This strategy randomly chooses to cooperate or defect in each round."},
    {"Grudger(Friedman)": "This strategy never defects first but once the opponent defects, it defects for all the subsequent rounds."}
]
scores = {"Cooperate, Cooperate": "3,3",
          "Defect, Defect": "1,1",
          "Cooperate, Defect": "0,5",
           "Defect, Cooperate": "5,0" }

moves = ["Cooperate", "C", "D", "Defect"]

another_game = ["Yes", "yes", "YES", "y", "Y"]
no_game = ["No", "no", "NO", "N", "n"]

def main():
    print("Hello,")
    print("Welcome to the Prisoner's Dilemma Tournament!")
    print("")
    print("In this tournament, you will be competing against another player or a computer or making the computer compete against itself in a series of rounds.")
    print("Each game will consist of 5 rounds, and you will have to choose whether to cooperate or betray your opponent in each round.")
    print("The goal is to maximize your score with strategic decisions.")
    print("")
    print("Instructions and notes:")
    print("1. PLEASE NOTE THAT YOU CANNOT PLAY A STRATEGY AGAINST IT'S TWIN BY YOURSELF OR WITH THE COMPUTER.")
    print("2. TIT FOR TAT AND GRUDGER CANNOT BE THE FIRST STRATEGIES IN THE COMPUTER VS. COMPUTER MODE.")
    print("3. PLEASE ONLY ENTER MODES AND OPTIONS IN 1 OR 2 AS AND WHERE IS REQUIRED.")
    print("4. PLEASE ONLY PICK FROM THE STRATEGIES AVAILABLE WITHIN THE CHOSEN MODE OF PLAYING.")
    print("5. PLEASE PROVIDE EXPLANATIONS FOR USER SPECIFIC STRATEGIES IN CASE ANY, FOR RESEARCH PURPOSES.")
    print("6. THE APPROPRIATE WAY TO ENTER MOVES ARE:\n   * Cooperate or C\n   * Defect or D\n- Please note that the game is case tolerant but intolerant to spelling errors.")
    print("")
    print("Let's get started!")
    print("")

    while True:
        player = input("How would you like to play?\n1. Yourself\n2. Computer against Computer\nPlease enter 1 or 2: ").strip()
        print("")
        if player == "1":
                print("")
                player_preference()
                break
        if player == "2":
                print("")
                computer_computer()
                break
        else:
            print("")
            print("Please pick a valid option number: ")
            continue
    new_game()

def new_game():
    while True:
        new_game = input("Would you like to play another game of 5 rounds? ").strip()
        print("")
        if new_game == another_game[0] or new_game == another_game[1] or new_game == another_game[2] or new_game == another_game[3] or new_game == another_game[4]:
            while True:
                player = input("How would you like to play?\n1. Yourself\n2. Computer against Computer\nPlease enter 1 or 2: ").strip()
                print("")
                if player == "1":
                    print("")
                    player_preference()
                    break
                if player == "2":
                    print("")
                    computer_computer()
                    break
                else:
                    print("Please pick a valid option number. ")
        elif new_game == no_game[0] or new_game == no_game[1] or new_game == no_game[2] or new_game == no_game[3] or new_game == no_game[4]:
            print("Thank you for playing ❤️")
            print("Here's a cookie 🍪~")
            break
        else:
            print("Please answer yes or no. ")
    
def player_preference():
    #Ask for player prefernce 
    while True:
        player1 = input("How would you like to play?\n1. Against another player\n2. Against the computer\nPlease enter 1 or 2: ").strip().lower()
        print("")

    #Human players 
        if player1 == "1":
            name1 = input("Player 1, please enter your name: ").strip().capitalize()
            while True:
                strategy1 = input(f"{name1.capitalize()}, which strategy would you like to use?: \n1. Given\n2. Your own\nPlease enter 1 or 2: ").strip().capitalize()
                if strategy1 == "1": 
                    print("")

                    print("Always Cooperate: This strategy always cooperates, regardless of the opponent's previous move.")
                    print("Always Defect: This strategy always defects, regardless of the opponent's previous move.")
                    print("Tit for tat: This strategy starts by cooperating and then mimics the opponent's previous move in subsequent rounds.")
                    print("Random: This strategy randomly chooses to cooperate or defect in each round.")
                    print("Grudger(Friedman): This strategy never defects first but once the opponent defects, it defects for all the subsequent rounds.")

                    print("")
                    pick = input("Please pick one: ").strip().title()
                    strategy1 = pick
                    while True:
                        if pick == strategies2[0] or pick == strategies2[1] or pick == strategies2[2] or pick == strategies2[3] or pick == strategies2[4]:
                            break
                        else:
                            pick = input("Please pick a valid strategy: ").strip().title()
                            strategy1 = pick
                            continue
                    break

                if strategy1 == "2":
                    own1 = input("What is the name of your strategy: ").strip().title()
                    input("Please explain your strategy in 1 or 2 lines: ").strip()
                    strategy1 = own1
                    print("")
                    break

                else: 
                    print("Please input a valid strategy option: ")
                    continue

            name2 = input("Player 2, please enter your name: ").strip().capitalize()
            while True:
                strategy2 = input(f"{name2.capitalize()}, which strategy would you like to use?: \n1. Given\n2. Your own\nPlease enter 1 or 2: ").strip().lower()
                if strategy2 == "1":
                    print("")

                    print("Always Cooperate: This strategy always cooperates, regardless of the opponent's previous move.")
                    print("Always Defect: This strategy always defects, regardless of the opponent's previous move.")
                    print("Tit for tat: This strategy starts by cooperating and then mimics the opponent's previous move in subsequent rounds.")
                    print("Random: This strategy randomly chooses to cooperate or defect in each round.")
                    print("Grudger(Friedman): This strategy never defects first but once the opponent defects, it defects for all the subsequent rounds.")
                    
                    print("")
                    pick = input("Please pick one: ").strip().title()
                    strategy2 = pick
                    while True:
                        if pick == strategies2[0] or pick == strategies2[1] or pick == strategies2[2] or pick == strategies2[3] or pick == strategies2[4]:
                            break
                        else:
                            pick = input("Please pick a valid strategy: ").strip().title()
                            strategy2 = pick
                            continue
                    break

                if strategy2 == "2":
                    own2 = input("What is the name of your strategy: ").strip().title()
                    input("Please explain your strategy in 1 or 2 lines: ").strip()
                    strategy2 = own2
                    break

                else:
                    print("Please enter a valid strategy option: ")
                    continue

            print("")
            print(f"'{name1.capitalize()}: {strategy1}' VS '{name2.capitalize()}: {strategy2}'")

            print("")

            total1 = 0
            total2 = 0

            for i in range(5):
                    print(f"Round {i + 1}")
                    move1 = get_move(f"{name1}, please choose your move: ")
                    move2 = get_move(f"{name2}, please choose your move: ")
                    print("")
                    print(f"{name1}: {move1}")
                    print(f"{name2}: {move2}")
                    print("")
                    print(scores_matrix(move1, move2))
                    print("")
                    score1, score2 = scores_matrix(move1, move2).split(",")
                    
                    total1 += int(score1)
                    total2 += int(score2)
                    
                    if total1 > total2:
                        winner = name1.capitalize()
                        strategy_winner = strategy1
                        winner_score = total1
                        loser = name2.capitalize()
                        strategy_loser = strategy2
                        loser_score = total2
                    elif total2 > total1:
                        winner = name2.capitalize()
                        strategy_winner = strategy2
                        winner_score = total2
                        loser = name1.capitalize()
                        strategy_loser = strategy1
                        loser_score = total1
                    elif total1 == total2:
                        winner = name1.capitalize()
                        strategy_winner = strategy1
                        winner_score = total1
                        loser = name2.capitalize()
                        strategy_loser = strategy2
                        loser_score = total2
                    
            if winner_score == loser_score:
                print("It's a tie!")
                table = [["1", winner, strategy_winner, winner_score], ["1", loser, strategy_loser, loser_score]]
            else:
                table = [["1", winner, strategy_winner, winner_score], ["2", loser, strategy_loser, loser_score]]
            print("                       ""Score Table")
            print(tabulate(table, headers=["RANK", "PLAYERS", "STRATEGY", "SCORE"], tablefmt="mixed_outline"))
            break
                    
    #Human and computer
        if player1 == "2":
            name1 = input("Player 1, please enter your name: ").strip().capitalize()
            while True:
                strategy1 = input(f"{name1.capitalize()}, which strategy would you like to use?: \n1. Given\n2. Your own\nPlease enter 1 or 2: ").strip().lower()
                if strategy1 == "1": 
                    print("")

                    print("Always Cooperate: This strategy always cooperates, regardless of the opponent's previous move.")
                    print("Always Defect: This strategy always defects, regardless of the opponent's previous move.")
                    print("Tit for tat: This strategy starts by cooperating and then mimics the opponent's previous move in subsequent rounds.")
                    print("Random: This strategy randomly chooses to cooperate or defect in each round.")
                    print("Grudger(Friedman): This strategy never defects first but once the opponent defects, it defects for all the subsequent rounds.")
                    
                    print("")
                    pick = input("Please pick one: ").strip().title()
                    strategy1 = pick
                    while True:
                        if pick == strategies2[0] or pick == strategies2[1] or pick == strategies2[2] or pick == strategies2[3] or pick == strategies2[4]:
                            break
                        else:
                            pick = input("Please pick a valid strategy: ").strip().title()
                            strategy1 = pick
                            continue     
                    break

                if strategy1 == "2":
                    own1 = input("What is the name of your strategy: ").strip().title()
                    input("Please explain your strategy in 1 or 2 lines: ").strip()
                    strategy1 = own1
                    break

                else:
                    print("Please enter a valid strategy option: ").strip()
                    continue

            print("")
            name2 = "Computer"
            strategy2 = random.choice(strategies2)
            print(f"'{name1}: {strategy1}' VS '{name2}: {strategy2}'")

            print("")

            total1 = 0
            total2 = 0
            last1 = None
            defected1 = False

            for i in range(5):
                print(f"Round {i + 1}")
                if strategy2 == strategies2[0]:
                    move2 = always_cooperate()
                if strategy2 == strategies2[1]:
                    move2 = always_defect()
                if strategy2 == strategies2[2]:
                    move2 = tit_for_tat(last1)
                if strategy2 == strategies2[3]:
                    move2 = Random()
                if strategy2 == strategies2[4]:
                    move2 = grudger(defected1)
                move1 = get_move(f"{name1.capitalize()}, please choose your move: ")
                print("")
                print(f"{name1.capitalize()}: {move1}")
                print(f"{name2}: {move2}")
                print("")
                print(f"{move1}, {move2}")
                print(scores_matrix(move1, move2))
                print("")
                score1, score2 = scores_matrix(move1, move2).split(",")

                total1 += int(score1)
                total2 += int(score2)
                last1 = move1
                if move1 == "Defect":
                    defected1 = True

                if total1 > total2:
                    winner = name1.capitalize()
                    strategy_winner = strategy1
                    winner_score = total1
                    loser = name2.capitalize()
                    strategy_loser = strategy2
                    loser_score = total2
                elif total2 > total1:
                    winner = name2.capitalize()
                    strategy_winner = strategy2
                    winner_score = total2
                    loser = name1.capitalize()
                    strategy_loser = strategy1
                    loser_score = total1
                elif total1 == total2:
                    winner = name1.capitalize()
                    strategy_winner = strategy1
                    winner_score = total1
                    loser = name2.capitalize()
                    strategy_loser = strategy2
                    loser_score = total2 

            if winner_score == loser_score:
                print("It's a tie!")
                table = [["1", winner, strategy_winner, winner_score], ["1", loser, strategy_loser, loser_score]]
            else:
                table = [["1", winner, strategy_winner, winner_score], ["2", loser, strategy_loser, loser_score]]
            print("                       ""Score Table")
            print(tabulate(table, headers=["RANK", "PLAYERS", "STRATEGY", "SCORE"], tablefmt="mixed_outline"))
            break

        else:
            print("Please enter a valid gaming option: ")
            continue

def computer_computer():
    while True: 
        strategy = input("How would you like the computer to choose a strategy?\n1. Choose it's own strategies\n2. Choose strategies for the computer\n3. Choose one strategy and let computer pick the other\nPlease enter 1, 2 or 3: ").strip()
        print("")
        if strategy == "1":
            strategy1 = random.choice(strategies1)
            strategy2 = random.choice(strategies2)
            while True:
                strategy2 == strategy1
                strategy2 = random.choice(strategies2)
                if strategy2 != strategy1:
                    break
            print("")
            print(f"{strategy1} VS. {strategy2}")
            print("")

            computer_game(strategy1, strategy2)
            break

        if strategy == "3":
            strategy1 = random.choice(strategies1)
            print(f"Computer 1: {strategy1}")
            print("")
            print("Tit for tat: This strategy starts by cooperating and then mimics the opponent's previous move in subsequent rounds.")
            print("Grudger(Friedman): This strategy never defects first but once the opponent defects, it defects for all the subsequent rounds.")                
            print("")
            pick = input("Please pick the strategy for Computer 2: ").strip().title()
            print("")
            strategy2 = pick
            while True:
                if pick == strategies2[2] or pick == strategies2[4]:
                    break
                else:
                    pick = input("Please pick a valid strategy: ").strip().title()
                    strategy2 = pick
                    continue
            print("")
            print(f"{strategy1} VS. {strategy2}")
            print("")

            computer_game(strategy1, strategy2)
            break

        if strategy == "2" :
            print("Always Cooperate: This strategy always cooperates, regardless of the opponent's previous move.")
            print("Always Defect: This strategy always defects, regardless of the opponent's previous move.")
            print("Random: This strategy randomly chooses to cooperate or defect in each round.")
            print("")
            while True:
                strategy1 = input("Please pick a strategy for Computer 1: ").strip().title()
                print("")
                if strategy1 == strategies1[0] or strategy1 == strategies1[1] or strategy1 == strategies1[2]:
                    break
                else:
                    print("Please pick a strategy from the given options only. ")
                    continue

            print("Tit for tat: This strategy starts by cooperating and then mimics the opponent's previous move in subsequent rounds.")
            print("Grudger(Friedman): This strategy never defects first but once the opponent defects, it defects for all the subsequent rounds.")
            print("")
            while True:
                strategy2 = input("Please pick a strategy for Computer 2: ").strip().title()
                print("")
                if strategy2 == strategies2[2] or strategy2 == strategies2[4]:
                    break
                else:
                    print("Please pick a strategy from the given options only. ")
                    continue
            print(f"{strategy1} VS. {strategy2}")
            print("")

            computer_game(strategy1, strategy2)
            break

        else:
            print("Please pick a valid strategy option. ")
            continue

def computer_game(m, n):
    total1 = 0
    total2 = 0
    last1 = None
    defected1 = False

    for i in range(5):
        print(f"Round {i + 1}")
        if m == strategies1[0]:
            move1 = always_cooperate()
            if n == strategies2[1]:
                move2 = always_defect()
            elif n == strategies2[2]:
                move2 = tit_for_tat(last1)
            elif n == strategies2[3]:
                move2 = Random()
            elif n == strategies2[4]:
                move2 = grudger(defected1)
        elif m == strategies1[1]:
            move1 = always_defect()
            if n == strategies2[0]:
                move2 = always_cooperate()
            elif n == strategies2[2]:
                move2 = tit_for_tat(last1)
            elif n == strategies2[3]:
                move2 = Random()
            elif n == strategies2[4]:
                move2 = grudger(defected1)
        elif m == strategies1[2]:
            move1 = Random()
            if n == strategies2[0]:
                move2 = always_cooperate()
            elif n == strategies2[1]:
                move2 = always_defect()
            elif n == strategies2[2]:
                move2 = tit_for_tat(last1)
            elif n == strategies2[4]:
                move2 = grudger(defected1)
        name1 = "Computer 1"
        name2 = "Computer 2"
        print(f"{name1}: {move1}")
        print(f"{name2}: {move2}")
        print("")
        print(f"{move1}, {move2}")
        print(scores_matrix(move1, move2))
        print("")

        score1, score2 = scores_matrix(move1, move2).split(",")
        total1 += int(score1)
        total2 += int(score2)

        last1 = move1
        if move1 == "Defect":
            defected1 = True

        if total1 > total2:
            name1 = "Computer 1"
            name2 = "Computer 2"
            winner = name1.capitalize()
            strategy_winner = m
            winner_score = total1
            loser = name2.capitalize()
            strategy_loser = n
            loser_score = total2
        elif total2 > total1:
            name1 = "Computer 1"
            name2 = "Computer 2 "
            winner = name2.capitalize()
            strategy_winner = n
            winner_score = total2
            loser = name1.capitalize()
            strategy_loser = m
            loser_score = total1
        elif total1 == total2:
            name1 = "Computer 1"
            name2 = "Computer 2"
            winner = name1
            strategy_winner = m
            winner_score = total1
            loser = name2
            strategy_loser = n
            loser_score = total2
    
    if winner_score == loser_score:
        print("It's a tie!")
        table = [["1", winner, strategy_winner, winner_score], ["1", loser, strategy_loser, loser_score]]
    else:
        table = [["1", winner, strategy_winner, winner_score], ["2", loser, strategy_loser, loser_score]]
    print("                     ""Score Table")
    print(tabulate(table, headers=["RANK", "PLAYERS", "STRATEGY", "SCORE"], tablefmt="mixed_outline"))
    
def normalise(move):
    move = move.strip().capitalize()
    if move == "Cooperate" or move == "C":
        return("Cooperate")
    if move == "Defect" or move == "D":
        return("Defect")
    return None

def get_move(prompt):
    while True:
        move = normalise(input(prompt))
        if move:
            return move
        print("Please enter Cooperate(C) or Defect(D).")

def always_cooperate():
    return("Cooperate")

def always_defect():
    return("Defect")

def tit_for_tat(opponent_last):
    if opponent_last == None:
        return("Cooperate")
    return(opponent_last)

def Random():
    return(random.choice(["Cooperate", "Defect"]))

def grudger(opponent_defected):
    if opponent_defected:
        return("Defect")
    return("Cooperate")

def scores_matrix(n, m):
    n = normalise(n)
    m = normalise(m)
    return scores.get(f"{n}, {m}")

if __name__ == "__main__":
    main()
