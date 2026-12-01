# Daniel Garcia & Ernest Velasquez

class Game:
    def __init__(self, currentPlayer = "O"):
        self.currentPlayer = currentPlayer

    def rotatePlayer(self):
        if self.currentPlayer == "O":
            self.currentPlayer = "X"
        else:
            self.currentPlayer = "O"