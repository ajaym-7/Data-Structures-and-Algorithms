# Two Sum
# Leetcode 2

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for index, num in enumerate(nums):
            need = target - num
            if need in seen:
                return seen[need], index
            seen[num] = index
        pass


if __name__ == "__main__":
    sol = Solution()

    arr = [2, 7, 11, 15]
    target = 9

    res = sol.twoSum(arr, target)
    print(res)