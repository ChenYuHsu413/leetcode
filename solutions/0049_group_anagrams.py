"""
49. Group Anagrams (Medium)
https://leetcode.com/problems/group-anagrams/
題型：Hash Map

思路：anagram 排序後會變成同一個字串，用排序後的字串當 key，把原字串分到同一組
複雜度：時間 O(n · k log k)、空間 O(n · k)（n 為字串數，k 為最長字串長度）
狀態：看提示
卡點：list 不能當 dict key（不可 hash），要轉成 str 或 tuple
其他解法：
1. 字母次數 tuple 當 key：
   count = [0] * 26
   for c in s:
       count[ord(c) - ord('a')] += 1
   key = tuple(count)
   為什麼可行：anagram 的 26 個字母次數完全相同，tuple 可 hash 所以能當 dict key
   複雜度：時間 O(n · k)、空間 O(n · k)
"""

from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs):
        groups = defaultdict(list)
        for s in strs:
            key = ''.join(sorted(s))
            groups[key].append(s)

        return list(groups.values())


if __name__ == "__main__":
    sol = Solution()

    # 題目不限定輸出順序，比較前先把組內、組間都排序
    def norm(groups):
        return sorted(sorted(g) for g in groups)

    assert norm(sol.groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"])) == norm([["bat"], ["nat", "tan"], ["ate", "eat", "tea"]])
    assert norm(sol.groupAnagrams([""])) == [[""]]
    assert norm(sol.groupAnagrams(["a"])) == [["a"]]
    print("all passed")
