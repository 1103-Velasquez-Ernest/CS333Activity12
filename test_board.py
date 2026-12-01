import unittest

from board import Board

class TestGame(unittest.TestCase):
    def test_str(self):
        board = Board()

        self.assertEqual(board.__str__(), "Test")

    def test_is_input_valid(self):
        board = Board()

        self.assertEqual(board.isInputValid(1), "Test")

    def test_update_board(self):
        board = Board()
        board.updateBoard(2)

        self.assertEqual(board.tiles, [2])

    def test_determine_winner(self):
        board = Board()

        self.assertEqual(board.determineWinner(), "X")

if __name__ == '__main__':
    unittest.main()