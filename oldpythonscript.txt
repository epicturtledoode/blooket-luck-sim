import random

# Odds 
cyberhack_odds = {
    "0": 3/74,
    "10": 4/74,
    "20": 15/74,
    "30": 15/74,
    "50": 14/74,
    "Double": 9/74,
    "Triple": 5/74,
    "Hack": 9/74
}

fishing_odds = {
    (1,10): 1/4, #Trash
    (10,25): 3/20, #Easy One start
    (20,45): 3/20,
    (30,65): 1/10,
    (50,100): 3/20, 
    (75,125): 1/20, #Great Catch start
    (100,150): 1/20,
    (100,200): 1/20,
    (150,350): 1/25,
    (250,750): 1/100, 
    (500,1000): 7/100, #Rare Find start
    (700,2200): 7/100,
    (1500,2500): 1/50,
    (1000,3000): 1/10,
    (2000,4000): 7/100,
    (3000,5000): 1/10, 
    (7000,10000): 2/25, #Epic Grab start
    (10000,15000): 3/20,
    (12000,20000): 2/25,
    (13000,25000): 2/25,
    (15000,30000): 1/20,
    (25000,50000): 2/25, #Catch of the Day start
    (50000,100000): 7/100,
    (250000,500000): 3/50,
    (500000,700000): 3/250, #Angler’s Legend start
    (750000,1000000): 17/400,
    (1000000,2000000): 21/2000,
    (1500000,2500000): 1/2000
}

# ------ Variables ------

gameLength = 420 #how many seconds the players would have to play the game (not how many seconds each trial will run for)
skill1 = 1
skill2 = 0
minAnswerTime = 4
maxAnswerTime = 7
wrongAnswerPenalty = 3 #how many seconds a player is stopped for if they answer incorrectly

gamemode = input("Choose the Blooket gamemode: Gold Quest, Fishing Frenzy, Cyber Hack: ").split()[0].lower()

try: 
    skill3 = int(input("\n3 players will be created.\nPlayer #1 will have 100% skill, meaning they get every question correct.\nPlayer #2 will have 0% skill, meaning they guess every question.\nAs a number 1-99, how much skill should Player #3 have? "))
except ValueError:
    skill3 = int(input("Please enter a number in integer form, e.x 50 "))

trials = int(input("How many trials do you want to run? Recommended: 20 "))

if gamemode == "cyber":
    for i in range(trials):
        cyberpoints1 = 0
        cyberpoints2 = 0
        cyberpoints3 = 0
        questions1 = gameLength / minAnswerTime

        while questions1 > 0:
            questions1 -= 1
            result = random.choices(list(cyberhack_odds.keys()), weights=list(cyberhack_odds.values()))[0]

            try:
                cyberpoints1 += int(result)
            except ValueError:
                if result == "Double":
                    cyberpoints1 *= 2
                elif result == "Triple":
                    cyberpoints1 *= 3
        
        print(str(cyberpoints1)+" trial "+str(i+1))

elif gamemode == "fishing":
    pass

elif gamemode == "gold":
    pass