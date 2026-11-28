"""
242. Valid Anagram (Easy)
https://leetcode.com/problems/valid-anagram/
題型：Hash Map

思路：先比長度，再用 dict 數 s 每個字元出現次數，掃 t 時逐一扣掉，扣不到就不是 anagram
複雜度：時間 O(n)、空間 O(k)（k 為字元種類數，只有小寫字母時為 O(1)）
狀態：看提示
卡點：無
其他解法：
1. Counter 比較：return Counter(s) == Counter(t)（需 from collections import Counter）
   為什麼可行：直接比兩邊的字元次數表，次數全部相同就是 anagram
   複雜度：時間 O(n)、空間 O(k)
2. 排序比較：return sorted(s) == sorted(t)
   為什麼可行：anagram 的字元組成相同，排序後一定一樣
   複雜度：時間 O(n log n)、空間 O(n)
"""

class Solution:
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False
        count = {}
        for c in s:
            count[c] = count.get(c, 0) + 1
        for c in t:
            if c not in count or count[c] == 0:
                return False
            count[c] -= 1
        return True


if __name__ == "__main__":
    sol = Solution()
    assert sol.isAnagram("anagram", "nagaram") == True
    assert sol.isAnagram("rat", "car") == False
    assert sol.isAnagram("ab", "a") == False
    print("all passed")
