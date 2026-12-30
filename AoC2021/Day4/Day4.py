# Bingo against a giant squid: numbers are drawn one at a time, and a board wins
# once a whole row or column has been called. A win scores the sum of the board's
# uncalled numbers times the number just drawn.
# For every draw, take out the boards that have just won and note their scores.
# Part 1 is the first score on that list. Part 2 would rather let the squid win,
# so it wants the last board to finish: the last score on the same list.

def scores(text):
    draws, *blocks = text.strip().split("\n\n")
    boards = []
    # turn each block of text into a 5 by 5 board of numbers
    for block in blocks:
        boards.append([[int(n) for n in row.split()] for row in block.split("\n")])
    called = set()
    wins = []
    for number in map(int, draws.split(",")):
        called.add(number)
        still_playing = []
        for board in boards:
            # the rows of the board, plus its columns
            lines = board + list(zip(*board))
            if any(called.issuperset(line) for line in lines):
                # this board just won: score it and take it out of the game
                left = sum(n for row in board for n in row if n not in called)
                wins.append(left * number)
            else:
                still_playing.append(board)
        boards = still_playing
    return wins

example = """7,4,9,5,11,17,23,2,0,14,21,24,10,16,13,6,15,25,12,22,18,20,8,19,3,26,1

22 13 17 11  0
 8  2 23  4 24
21  9 14 16  7
 6 10  3 18  5
 1 12 20 15 19

 3 15  0  2 22
 9 18 13 17  5
19  8  7 25 23
20 11 10 24  4
14 21 16 12  6

14 21 17 24  4
10 16 15  9 19
18  8 23 26 20
22 11 13  6  5
 2  0 12  3  7
"""
assert scores(example)[0] == 4512
assert scores(example)[-1] == 1924

with open("input.txt") as f:
    wins = scores(f.read())

print("Part 1:", wins[0])
print("Part 2:", wins[-1])
