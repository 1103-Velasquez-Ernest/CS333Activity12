# Daniel Garcia & Ernest Velasquez

class Board:
    def __init__(self, winningCombination = [], tiles = [1]):
        self.winningCombination = winningCombination
        self.tiles = tiles

    def __str__(self):
        return ""

    def isInputValid(self, input):
        return 0

    def updateBoard(self, index):
        pass

    def determineWinner(self):
        return ""