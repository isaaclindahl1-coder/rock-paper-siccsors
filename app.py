import csv 
import time

class invalidResultError(Exception):
    """
    Both recording methods must accept win, loss or tie regardless of capitalization.
    Any other value, including non-string values, must raise
    """


class player:
    series_wins = 0
    series_losses = 0
    series_ties = 0
    round_wins = 0
    round_losses = 0 
    round_ties = 0


    def __init__(self, name: str, plays):  #Initialize the name, plays and statistics.
        self.name = name
        self.plays = plays
        self.series = [self.series_wins, self.series_ties, self.series_losses] 
        self.rounds = [self.round_wins, self.round_ties, self.round_losses]
        
        pass
    def get_play(round_number):  #Return the play for match 1 through 5 (one-based)
        pass
    def record_round(result):  #Increment the appropriate round statistic.
        pass
    def record_series(result):  #Increment the appropriate series statistic
        pass






    def __str__(self):   #Return a readable representation of the player and statistics. 
        pass

if __name__ == "__main__":
    player1=player("Zoro", ["r","p","s","r","r"])
    player2=player("luffy", ["p","r","s","s","p"])
