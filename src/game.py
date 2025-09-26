from .board import Board
import time
class Game:
    def __init__(self, p1, p2):
        self.board = Board()
        self.players = [p1, p2]
        self.turn = 0  # index into players

    def play(self):
        while True:
            print("\n" + self.board.render())
            player = self.players[self.turn]
            pos = player.move(self.board)
            self.board.place(pos, player.mark)

            w = self.board.winner()
            if w:
                print("\n" + self.board.render())
                for _ in range(2):  # Repeat the animation 3 times
                    for dots in ["", ".", "..", "..."]:
                        print(f"\rAnd{dots}   ", end="", flush=True)
                        time.sleep(0.5)
                time.sleep(2)
                print(f"\n{player.name} ({w}) win!")
                return
            if self.board.is_full():
                print("\n" + self.board.render())
                for _ in range(2):  # Repeat the animation 3 times
                    for dots in ["", ".", "..", "..."]:
                        print(f"\rAnd{dots}   ", end="", flush=True)
                        time.sleep(0.5)
                time.sleep(2)
                print("\nIt's a draw!")
                return

            self.turn = 1 - self.turn