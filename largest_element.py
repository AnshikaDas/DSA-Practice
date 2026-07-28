class Solution:
    def arraySum(self, arr):
        sum = 0
        for i in arr:
            sum = sum + i
        return sum

obj = Solution()
print(obj.arraySum([10, 20, 30]))