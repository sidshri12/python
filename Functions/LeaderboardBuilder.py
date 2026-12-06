names = ["Ava", "Ben", "Cy", "Dee"] 
scores = [120, 95, 150, 110] 

def build_leaderboard(namesL, scoresL):
    return zip(names, scores)

def main():
    leaderboard = build_leaderboard(names, scores)
    print(sorted(leaderboard, key=))

main()