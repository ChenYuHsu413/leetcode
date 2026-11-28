"""
238. Product of Array Except Self (Medium)
https://leetcode.com/problems/product-of-array-except-self/
題型：Prefix Product

思路：left[i] 是 i 左邊所有數的乘積，right[i] 是 i 右邊所有數的乘積，答案就是 left[i] * right[i]
複雜度：時間 O(n)、空間 O(n)（left、right 兩個額外陣列）
狀態：看提示
卡點：沒看到題目規定不能用除法；left 的公式要用前一個值（left[i] = left[i-1] * nums[i-1]）
其他解法：
1. O(1) 額外空間：先把左邊乘積直接存進 ans，再從右往左用一個變數 right 累乘
   ans = [1] * n
   for i in range(1, n):
       ans[i] = ans[i-1] * nums[i-1]
   right = 1
   for i in range(n - 1, -1, -1):
       ans[i] *= right
       right *= nums[i]
   為什麼可行：right 變數在往左走時剛好等於 i 右邊所有數的乘積，不用另外存整個 right 陣列
   複雜度：時間 O(n)、空間 O(1)（輸出陣列 ans 不計）
2. 除法解（題目禁止，僅供理解）：先算全部非 0 數字的乘積，再依 0 的個數分情況
   zeros = nums.count(0)
   if zeros > 1:
       return [0] * n                                # 兩個以上 0，每個位置都會乘到 0
   prod = 1
   for x in nums:
       if x != 0:
           prod *= x
   if zeros == 1:
       return [prod if x == 0 else 0 for x in nums]  # 只有 0 的位置不會乘到 0
   return [prod // x for x in nums]                  # 沒有 0，直接整除
   為什麼可行：除了自己以外的乘積 = 全部乘積 / 自己，0 不能當除數所以要另外處理
   複雜度：時間 O(n)、空間 O(1)（輸出陣列不計）
"""

class Solution:
    def productExceptSelf(self, nums):
        left = [1] * len(nums)
        right = [1] * len(nums)
        ans = [1] * len(nums)
        for i in range(1, len(nums)):
            left[i] = left[i-1] * nums[i-1]
        for i in range(len(nums)-2, -1, -1):
            right[i] = right[i+1] * nums[i+1]
        for i in range(len(nums)):
            ans[i] = left[i] * right[i]
        return ans


if __name__ == "__main__":
    sol = Solution()
    assert sol.productExceptSelf([1, 2, 3, 4]) == [24, 12, 8, 6]
    assert sol.productExceptSelf([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]
    assert sol.productExceptSelf([0, 0, 2]) == [0, 0, 0]
    print("all passed")
