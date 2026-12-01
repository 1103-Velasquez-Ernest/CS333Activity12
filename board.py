# Daniel Garcia & Ernest Velasquez

class Board:
    def __init__(self, winningCombination = [
                [1, 4, 7], 
                [2, 5, 8],  
                [3, 6, 9],  
                [1, 2, 3],  
                [4, 5, 6], 
                [7, 8, 9],  
                [1, 5, 9],  
                [3, 5, 7]   
            ], tiles = [1,2,3,4,5,6,7,8,9], boardDisplay = ""):
        self.winningCombination = winningCombination
        self.tiles = tiles
        self.boardDisplay = boardDisplay

    def __str__(self):
        for self.tiles in range(1,10):
            if(self.tiles % 3 == 0):
                self.boardDisplay += " | " + str(self.tiles) + " | \n"
            else:
                self.boardDisplay += " | " + str(self.tiles)

        return self.boardDisplay 

    def isInputValid(self, userInput):
        userInput = int(userInput)
        if(userInput > 0 and userInput < 10):
            return 1
        else:
            return 0

    def updateBoard(self, index, symbol):
        if self.isInputValid(index):
            self.tiles[index - 1] = symbol

    def determineWinner(self):
        for comb in self.winningCombination:
            if(self.tiles[comb[0] - 1] == "X" and self.tiles[comb[1] - 1] == "X" and self.tiles[comb[2] - 1] == "X"):
                return "X"
            elif(self.tiles[comb[0] - 1] == "O" and self.tiles[comb[1] - 1] == "O" and self.tiles[comb[2] - 1] == "O"):
                return "O"
        return ""

    def ifDraw(self):
        return True
