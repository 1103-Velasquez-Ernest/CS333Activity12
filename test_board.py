import unittest

from board import Board

class TestGame(unittest.TestCase):
    def test_str(self):
        board = Board()

        self.assertEqual(board.__str__(), ' | 1 | 2 | 3 | \n | 4 | 5 | 6 | \n | 7 | 8 | 9 | \n')

    def test_is_input_valid(self):
        board = Board()

        self.assertEqual(board.isInputValid(1), 1)

    def test_update_board(self):
        board = Board()
        board.updateBoard(2, "X")

        self.assertEqual(board.tiles[2 - 1], "X")

    def test_determine_winner_X(self):
        board = Board()
        board.updateBoard(1, "X")
        board.updateBoard(4, "X")
        board.updateBoard(7, "X")

        self.assertEqual(board.determineWinner(), "X")

    def test_determine_winner_O(self):
        board = Board()
        board.updateBoard(3, "O")
        board.updateBoard(6, "O")
        board.updateBoard(9, "O")

        self.assertEqual(board.determineWinner(), "O")

    def test_if_draw(self):
        board = Board()

        self.assertTrue(board.ifDraw())

if __name__ == '__main__':
    unittest.main()
