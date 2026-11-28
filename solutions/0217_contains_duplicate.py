"""
217. Contains Duplicate (Easy)
https://leetcode.com/problems/contains-duplicate/
題型：Hash Set

思路：邊走邊把數字放進 set，遇到已經在 set 裡的數字就代表有重複
複雜度：時間 O(n)、空間 O(n)
狀態：自己寫出
卡點：一開始用小寫 true/false，Python 布林值要大寫
其他解法：
1. 一行解：return len(set(nums)) != len(nums)
   為什麼可行：set 去重後長度變短，代表原本有重複
   複雜度：時間 O(n)、空間 O(n)
2. 排序後比較相鄰元素：nums.sort() 後檢查是否有 nums[i] == nums[i - 1]
   為什麼可行：排序後相同的數字一定相鄰
   複雜度：時間 O(n log n)、空間 O(1)（原地排序，不計排序內部空間）
"""

class Solution:
    def containsDuplicate(self, nums):
        seen = set()
        for x in nums:
            if x in seen:
                return True
            seen.add(x)
        return False


if __name__ == "__main__":
    s = Solution()
    assert s.containsDuplicate([1, 2, 3, 1]) == True
    assert s.containsDuplicate([1, 2, 3, 4]) == False
    assert s.containsDuplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]) == True
    print("all passed")
