gamemode = input("Choose the Blooket gamemode: Gold Quest, Fishing Frenzy, Cyber Hack: ").split()[0].lower()
try: 
    skill3 = int(input("\n3 players will be created.\nPlayer #1 will have 100% skill, meaning they get every question correct.\nPlayer #2 will have 0% skill, meaning they guess every question.\nAs a number 1-99, how much skill should Player #3 have? "))
except ValueError:
    skill3 = int(input("Please enter a number in integer form, e.x 50 "))
print(str(skill3))