# Level #14
# IS 303 - Hilton
# Rylek Staker

#creating the TeamSeason class, each object is one team for one season
class TeamSeason:

    def __init__(
        self,
        name,
        year,
        wins,
        losses,
        ot_losses,
        win_pct,
        goals_for,
        goals_against
    ):
        self.name = name
        self.year = year
        self.wins = wins
        self.losses = losses
        self.ot_losses = ot_losses
        self.win_pct = win_pct
        self.goals_for = goals_for
        self.goals_against = goals_against

    # calculating the goal differential
    def goal_differential(self):
        return self.goals_for - self.goals_against

    # checking if the team won more games than they lost
    def is_winning_record(self):
        return self.wins > self.losses

    # turning the object into a dictionary so pandas can make rows
    def to_dictionary(self):
        return {
            "Team": self.name,
            "Year": self.year,
            "Wins": self.wins,
            "Losses": self.losses,
            "OT Losses": self.ot_losses,
            "Win %": self.win_pct,
            "Goals For": self.goals_for,
            "Goals Against": self.goals_against,
            "Goal Differential": self.goal_differential(),
            "Winning Record": self.is_winning_record()
        }
