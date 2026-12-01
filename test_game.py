import unittest

from game import Game

class TestGame(unittest.TestCase):
    def test_current_player(self):
        game = Game()
        game.rotatePlayer()
        
        self.assertEqual(game.currentPlayer, "X")

if __name__ == '__main__':
    unittest.main()