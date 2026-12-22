# Time: O(n^2) | Space: O(n^2)
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        x, y = len(board), len(board[0])

        rows = defaultdict(set)
        cols = defaultdict(set)
        boxes = defaultdict(set)

        for r in range(x):
            for c in range(y):
                num = board[r][c]

                if num == ".":
                    continue

                box = (r // 3, c // 3)

                if (num in rows[r] or
                    num in cols[c] or
                    num in boxes[box]):
                    return False

                rows[r].add(num)
                cols[c].add(num)
                boxes[box].add(num)

        return True