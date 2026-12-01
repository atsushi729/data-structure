import unittest


class Board:
    WINNING_LINES = (
        (1, 2, 3),
        (4, 5, 6),
        (7, 8, 9),
        (1, 4, 7),
        (2, 5, 8),
        (3, 6, 9),
        (1, 5, 9),
        (3, 5, 7),
    )

    def __init__(self):
        self._spots = {i: str(i) for i in range(1, 10)}

    def place(self, position: int, symbol: str) -> None:
        if position not in self._spots:
            raise ValueError("Invalid position")

        if self._spots[position] in ("X", "O"):
            raise ValueError("Position already occupied")

        self._spots[position] = symbol

    def has_winner(self) -> bool:
        return any(
            self._spots[a] == self._spots[b] == self._spots[c]
            for a, b, c in self.WINNING_LINES
        )

    def is_full(self) -> bool:
        return all(
            spot in ("X", "O")
            for spot in self._spots.values()
        )

    def display(self) -> str:
        return "\n".join(
            "|" + "|".join(
                self._spots[i + j] for j in range(3)
            ) + "|"
            for i in range(1, 10, 3)
        )


class Game:
    def __init__(self):
        self._board = Board()
        self._turn = 0

    @property
    def current_player(self) -> int:
        return self._turn % 2 + 1

    @property
    def current_symbol(self) -> str:
        return "X" if self._turn % 2 == 0 else "O"

    def run(self) -> None:
        while True:
            print(self._board.display())

            choice = input(
                f"Player {self.current_player} (1-9 or q): "
            )

            if choice == "q":
                print("Game cancelled")
                return

            try:
                self._board.place(
                    int(choice), self.current_symbol
                )
            except ValueError as error:
                print(error)
                continue

            if self._board.has_winner():
                print(self._board.display())
                print(f"Player {self.current_player} wins!")
                return

            if self._board.is_full():
                print(self._board.display())
                print("Draw!")
                return

            self._turn += 1


if __name__ == "__main__":
    game = Game()
    game.run()


## test
# class TestTiktak(unittest.TestCase):
#     def test_board_place_and_display(self):
#         board = Board()
#         board.place(1, "X")
#         board.place(2, "O")
#         expected_display = "|X|O|3|\n|4|5|6|\n|7|8|9|"
#         self.assertEqual(board.display(), expected_display)
#
#     def test_board_has_winner(self):
#         board = Board()
#         board.place(1, "X")
#         board.place(2, "X")
#         board.place(3, "X")
#         self.assertTrue(board.has_winner())
#
#     def test_board_is_full(self):
#         board = Board()
#         for i in range(1, 10):
#             board.place(i, "X" if i % 2 == 0 else "O")
#         self.assertTrue(board.is_full())
