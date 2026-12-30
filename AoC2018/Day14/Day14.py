# Two elves keep adding scores to a scoreboard by combining their current
# recipes, and we want the ten scores that come after the first N. Just play it
# out: a bytearray holds millions of single digits without much memory.
# Part 2 turns it around: how many scores come before the first time the input
# shows up. Compare the end of the board after every single digit added.

# hands back the same board each time it grows by one score
def grow():
    board = bytearray([3, 7])
    a, b = 0, 1
    while True:
        # the two current scores make the next one or two digits
        total = board[a] + board[b]
        if total >= 10:
            board.append(1)
            yield board
        board.append(total % 10)
        yield board
        # each elf moves forward by their current score plus one
        a = (a + 1 + board[a]) % len(board)
        b = (b + 1 + board[b]) % len(board)

def next_ten(recipes):
    for board in grow():
        if len(board) >= recipes + 10:
            return "".join(map(str, board[recipes:recipes + 10]))

def recipes_before(digits):
    wanted = bytearray(map(int, digits))
    for board in grow():
        if board.endswith(wanted):
            return len(board) - len(wanted)

assert next_ten(9) == "5158916779"
assert next_ten(5) == "0124515891"
assert next_ten(18) == "9251071085"
assert next_ten(2018) == "5941429882"
assert recipes_before("51589") == 9
assert recipes_before("01245") == 5
assert recipes_before("92510") == 18
assert recipes_before("59414") == 2018

with open("input.txt") as f:
    puzzle = f.read().strip()

print("Part 1:", next_ten(int(puzzle)))
print("Part 2:", recipes_before(puzzle))
