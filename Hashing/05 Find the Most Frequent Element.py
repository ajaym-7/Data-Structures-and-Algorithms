# Find the Most Frequent Element

# input: arr = [1, 3, 2, 3, 4, 3, 2, 2, 2]
# output: 2

class Solution:
    def freqCounter(self, nums: list[int]) -> int:
        map = {}
        for num in nums:
            map[num] = map.get(num, 0) + 1
        mostFreqK = None
        maxFreqV = 0
        for k, v in map.items():
            if v > maxFreqV:
                maxFreqV = v
                mostFreqK = k
        return mostFreqK

if __name__ == "__main__":
    sol = Solution()

    nums = [1, 3, 2, 3, 4, 3, 2, 2, 2]
    res = sol.freqCounter(nums)
    print(res)

