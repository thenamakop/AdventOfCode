# Two elves keep adding scores to a scoreboard by combining their current
# recipes, and we want the ten scores that come after the first N. Just play it
# out: a bytearray holds millions of single digits without much memory.

def next_ten(recipes):
    board = bytearray([3, 7])
    a, b = 0, 1
    while len(board) < recipes + 10:
        total = board[a] + board[b]
        if total >= 10:
            board.append(1)
        board.append(total % 10)
        a = (a + 1 + board[a]) % len(board)
        b = (b + 1 + board[b]) % len(board)
    return "".join(map(str, board[recipes:recipes + 10]))

assert next_ten(9) == "5158916779"
assert next_ten(5) == "0124515891"
assert next_ten(18) == "9251071085"
assert next_ten(2018) == "5941429882"

with open("input.txt") as f:
    puzzle = f.read().strip()

print("Part 1:", next_ten(int(puzzle)))
