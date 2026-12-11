class Solution:
    def solveSudoku(self, board: List[List[str]]) -> None:

        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]

        empty = []
        digits = set("123456789")

        for r in range(9):
            for c in range(9):

                b = (r // 3) * 3 + c // 3

                if board[r][c] == ".":
                    empty.append((r, c))
                else:
                    num = board[r][c]
                    rows[r].add(num)
                    cols[c].add(num)
                    boxes[b].add(num)

        def solve():

            if not empty:
                return True

            index = -1
            best = digits

            for i, (r, c) in enumerate(empty):

                b = (r // 3) * 3 + c // 3

                possible = digits - rows[r] - cols[c] - boxes[b]

                if not possible:
                    return False

                if index == -1 or len(possible) < len(best):
                    index = i
                    best = possible

                if len(best) == 1:
                    break

            r, c = empty.pop(index)
            b = (r // 3) * 3 + c // 3

            for num in best:

                board[r][c] = num

                rows[r].add(num)
                cols[c].add(num)
                boxes[b].add(num)

                if solve():
                    return True

                board[r][c] = "."

                rows[r].remove(num)
                cols[c].remove(num)
                boxes[b].remove(num)

            empty.insert(index, (r, c))

            return False

        solve()