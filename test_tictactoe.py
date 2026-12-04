import unittest

from tictactoe import (
    available_moves,
    best_move,
    is_draw,
    new_board,
    play,
    winner,
)


class TicTacToeTests(unittest.TestCase):
    def test_new_board(self):
        self.assertEqual(new_board(), [" "] * 9)

    def test_winner_rows_columns_and_diagonals(self):
        board = ["X", "X", "X", "O", "O", " ", " ", " ", " "]
        self.assertEqual(winner(board), "X")
        board = ["O", "X", " ", "O", "X", " ", "O", " ", " "]
        self.assertEqual(winner(board), "O")
        board = ["X", "O", " ", " ", "X", "O", " ", " ", "X"]
        self.assertEqual(winner(board), "X")

    def test_no_winner(self):
        self.assertIsNone(winner(new_board()))

    def test_is_draw(self):
        board = ["X", "O", "X", "X", "O", "O", "O", "X", "X"]
        self.assertTrue(is_draw(board))

    def test_play_validates_moves(self):
        board = new_board()
        play(board, 0, "X")
        with self.assertRaises(ValueError):
            play(board, 0, "O")
        with self.assertRaises(ValueError):
            play(board, 9, "O")
        with self.assertRaises(ValueError):
            play(board, 1, "Z")

    def test_available_moves(self):
        board = play(new_board(), 4, "X")
        self.assertEqual(len(available_moves(board)), 8)

    def test_best_move_takes_win(self):
        board = ["X", "X", " ", "O", "O", " ", " ", " ", " "]
        self.assertEqual(best_move(board, "X"), 2)

    def test_best_move_blocks_opponent(self):
        board = ["X", "X", " ", "O", " ", " ", " ", " ", " "]
        self.assertEqual(best_move(board, "O"), 2)

    def test_best_move_does_not_mutate_board(self):
        board = ["X", "X", " ", "O", " ", " ", " ", " ", " "]
        before = list(board)
        best_move(board, "O")
        self.assertEqual(board, before)

    def test_best_move_alpha_beta_keeps_win_block_and_board(self):
        winning_board = ["X", "X", " ", "O", "O", " ", " ", " ", " "]
        self.assertEqual(best_move(winning_board, "X"), 2)
        blocking_board = ["X", "X", " ", "O", " ", " ", " ", " ", " "]
        before = list(blocking_board)
        self.assertEqual(best_move(blocking_board, "O"), 2)
        self.assertEqual(blocking_board, before)

    def test_best_move_empty_board_picks_center_or_corner(self):
        board = new_board()
        self.assertIn(best_move(board, "X"), (0, 2, 4, 6, 8))


class WinnerLineTests(unittest.TestCase):
    def test_row_win(self):
        from tictactoe import winner_line

        board = ["X", "X", "X", "O", "O", " ", " ", " ", " "]
        self.assertEqual(winner_line(board), (0, 1, 2))

    def test_column_win(self):
        from tictactoe import winner_line

        board = ["O", "X", " ", "O", "X", " ", "O", " ", " "]
        self.assertEqual(winner_line(board), (0, 3, 6))

    def test_diagonal_win(self):
        from tictactoe import winner_line

        board = ["X", "O", " ", " ", "X", "O", " ", " ", "X"]
        self.assertEqual(winner_line(board), (0, 4, 8))

    def test_no_winner(self):
        from tictactoe import winner_line

        self.assertIsNone(winner_line(new_board()))

    def test_invalid_board_raises(self):
        from tictactoe import winner_line

        with self.assertRaises(ValueError):
            winner_line(["X"])


class EvaluateTests(unittest.TestCase):
    def test_empty_board_is_zero(self):
        from tictactoe import evaluate

        self.assertEqual(evaluate(new_board(), "X"), 0)

    def test_mark_line_is_positive(self):
        from tictactoe import evaluate

        board = ["X", "X", "X", "O", "O", " ", " ", " ", " "]
        self.assertEqual(evaluate(board, "X"), 10)

    def test_opponent_line_is_negative(self):
        from tictactoe import evaluate

        board = ["O", "O", "O", "X", "X", " ", " ", " ", " "]
        self.assertEqual(evaluate(board, "X"), -10)

    def test_mixed_lines_cancel(self):
        from tictactoe import evaluate

        board = ["X", "X", "X", "O", "O", "O", " ", " ", " "]
        self.assertEqual(evaluate(board, "X"), 0)

    def test_validates_board_and_mark(self):
        from tictactoe import evaluate

        with self.assertRaises(ValueError):
            evaluate(["X"], "X")
        with self.assertRaises(ValueError):
            evaluate(new_board(), "Z")


class ReplayTests(unittest.TestCase):
    def test_empty_list_returns_new_board(self):
        from tictactoe import replay

        self.assertEqual(replay([]), new_board())

    def test_sequence_produces_expected_board(self):
        from tictactoe import replay

        board = replay([4, 0, 8, 2, 6])
        self.assertEqual(
            board,
            ["O", " ", "O", " ", "X", " ", "X", " ", "X"],
        )

    def test_custom_first_mark(self):
        from tictactoe import replay

        self.assertEqual(replay([0], first="O")[0], "O")

    def test_occupied_move_raises(self):
        from tictactoe import replay

        with self.assertRaises(ValueError):
            replay([0, 0])

    def test_out_of_range_raises(self):
        from tictactoe import replay

        with self.assertRaises(ValueError):
            replay([9])


class RenderTests(unittest.TestCase):
    def test_render_board(self):
        from tictactoe import render_board

        board = ["X", " ", "O", " ", "X", " ", " ", " ", "O"]
        rendered = render_board(board)
        lines = rendered.splitlines()
        self.assertEqual(len(lines), 5)
        self.assertEqual(lines[0], " X |   | O")
        self.assertEqual(lines[1], "---+---+---")

    def test_render_rejects_bad_board(self):
        from tictactoe import render_board

        with self.assertRaises(ValueError):
            render_board(["X"])


class FromTextTests(unittest.TestCase):
    def test_parses_dots_as_empty(self):
        from tictactoe import from_text

        self.assertEqual(
            from_text("X.O...X.O"),
            ["X", " ", "O", " ", " ", " ", "X", " ", "O"],
        )

    def test_rejects_wrong_length(self):
        from tictactoe import from_text

        with self.assertRaises(ValueError):
            from_text("XO")


class GameStatusTests(unittest.TestCase):
    def test_x_win(self):
        from tictactoe import game_status

        board = ["X", "X", "X", "O", "O", " ", " ", " ", " "]
        self.assertEqual(
            game_status(board),
            {"state": "won", "winner": "X", "line": (0, 1, 2)},
        )

    def test_o_win(self):
        from tictactoe import game_status

        board = ["O", "X", " ", "O", "X", " ", "O", " ", " "]
        self.assertEqual(
            game_status(board),
            {"state": "won", "winner": "O", "line": (0, 3, 6)},
        )

    def test_draw(self):
        from tictactoe import game_status

        board = ["X", "O", "X", "X", "O", "O", "O", "X", "X"]
        self.assertEqual(
            game_status(board),
            {"state": "draw", "winner": None, "line": None},
        )

    def test_in_progress(self):
        from tictactoe import game_status

        self.assertEqual(
            game_status(new_board()),
            {"state": "in_progress", "winner": None, "line": None},
        )

    def test_invalid_board_raises(self):
        from tictactoe import game_status

        with self.assertRaises(ValueError):
            game_status(["X"])


if __name__ == "__main__":
    unittest.main()
