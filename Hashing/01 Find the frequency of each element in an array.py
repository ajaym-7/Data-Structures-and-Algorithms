# Find the freq of each element in an array

class Solution:
    def freq(self, nums: list) -> dict:

        map = {}
        for num in nums:

            map[num] = map.get(num, 0) + 1
        return map

if __name__ == "__main__":
    nums = [1, 1, 2,3 ,4,5,5,3]
    sol = Solution()
    result = sol.freq(nums)

    print("Input", nums)
    print("Output", result)
