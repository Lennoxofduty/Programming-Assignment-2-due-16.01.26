print("=== SCORING SYSTEM ===")

teams = 4
people_per_team = 5
exams = 5
pass_mark = 60

team_overall_averages = []

for exam in range(1, exams + 1):
    print("=== TEST RESULTS FOR EXAM", exam, "===")

    for team in range(1, teams + 1):
        print("Entering scores for Team", team)

        team_scores = []

        for person in range(1, people_per_team + 1):
            score = float(input("Enter your test score (out of 100): "))
            team_scores.append(score)

        total = sum(team_scores)
        average = total / people_per_team

        print("Team", team, "average score was:", average)

        if average >= pass_mark:
            print("Passed: True")
        else:
            print("Passed: False")

        
        if exam == 1:
            team_overall_averages.append(average)
        else:
            team_overall_averages[team - 1] = team_overall_averages[team - 1] + average


print("=== FINAL TEAM AVERAGES ===")

for team in range(teams):
    team_overall_averages[team] = team_overall_averages[team] / exams
    print("Team", team + 1, "overall average:", team_overall_averages[team])


highest_average = max(team_overall_averages)
winning_team = team_overall_averages.index(highest_average) + 1

print("The winning team is Team", winning_team,
      "with an average of", highest_average)