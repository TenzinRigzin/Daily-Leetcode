class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        def sum_max(arr: list[int]) -> int:
            n = len(arr)
            stack: list[int] = []
            total = 0

            for i in range(n + 1):
                while stack and (i == n or arr[stack[-1]] < arr[i]):
                    mid = stack.pop()
                    left = stack[-1] if stack else -1
                    total += arr[mid] * (mid - left) * (i - mid)
                stack.append(i)

            return total

        return sum_max(nums) + sum_max([-x for x in nums])