"""
36. Valid Sudoku (Medium)
https://leetcode.com/problems/valid-sudoku/
題型：Hash Set

思路：每一列、每一行、每個九宮格各用一個 set 記錄看過的數字，掃一遍盤面，重複出現就無效
複雜度：時間 O(1)、空間 O(1)（盤面固定 9×9，最多 81 格；若推廣成 n×n 則為 O(n²)）
狀態：看解答
卡點：九宮格編號 (r // 3) * 3 + (c // 3)；要同時維護列、行、九宮格三組 set
其他解法：無
"""

class Solution:
    def isValidSudoku(self, board):
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]

        for r in range(9):
            for c in range(9):
                v = board[r][c]
                if v == ".":
                    continue
                b = (r // 3) * 3 + (c // 3)
                if v in rows[r] or v in cols[c] or v in boxes[b]:
                    return False
                rows[r].add(v)
                cols[c].add(v)
                boxes[b].add(v)
        return True


if __name__ == "__main__":
    sol = Solution()
    board1 = [
        ["5", "3", ".", ".", "7", ".", ".", ".", "."],
        ["6", ".", ".", "1", "9", "5", ".", ".", "."],
        [".", "9", "8", ".", ".", ".", ".", "6", "."],
        ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
        ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
        ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
        [".", "6", ".", ".", ".", ".", "2", "8", "."],
        [".", ".", ".", "4", "1", "9", ".", ".", "5"],
        [".", ".", ".", ".", "8", ".", ".", "7", "9"],
    ]
    assert sol.isValidSudoku(board1) == True

    # LeetCode 範例 2：左上角 5 改成 8，第 0 行與左上九宮格都有兩個 8
    board2 = [row[:] for row in board1]
    board2[0][0] = "8"
    assert sol.isValidSudoku(board2) == False

    # 只在九宮格內重複（列、行都沒重複）
    board3 = [["."] * 9 for _ in range(9)]
    board3[0][0] = "1"
    board3[1][1] = "1"
    assert sol.isValidSudoku(board3) == False
    print("all passed")
