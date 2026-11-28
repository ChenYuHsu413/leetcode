"""
1. Two Sum (Easy)
https://leetcode.com/problems/two-sum/
題型：Hash Map

思路：用 dict 記「數字 → 位置」，每次檢查 target - x 有沒有看過
複雜度：時間 O(n)、空間 O(n)
狀態：看提示
卡點：一開始寫成 seen[x]，應為 seen[need]，造成 KeyError
其他解法：
1. 兩層迴圈暴力解：檢查每一對 i < j，nums[i] + nums[j] == target 就回傳 [i, j]
   為什麼可行：窮舉所有數對，題目保證有解，一定找得到
   複雜度：時間 O(n²)、空間 O(1)
"""

class Solution:
    def twoSum(self, nums, target):
        # 建立一個dict紀錄有看過的數字的位置 seen[數字] = 位置
        seen = {}
        for i, x in enumerate(nums):
            # 找出所需數字
            need = target - x
            # 如果所需數字曾經出現過
            if need in seen:
                # 直接回傳之前記下的位置跟當前數字位置
                return [seen[need], i]
            # 所需數字沒出現過的話, 存進見過數字dict
            seen[x] = i


if __name__ == "__main__":
    s = Solution()
    assert s.twoSum([2, 7, 11, 15], 9) == [0, 1]
    assert s.twoSum([3, 2, 4], 6) == [1, 2]
    assert s.twoSum([3, 3], 6) == [0, 1]
    print("all passed")
