# Find the first repeating element

class Solution:
    def firstRe(self, nums: list) -> int:

        map = set()

        for num in nums:
            if num in map:
                return num
            map.add(num)
        return


if __name__ == "__main__":

    nums = [1,2,3,4,1,5]

    sol = Solution()
    result = sol.firstRe(nums)

    print("Input", nums)
    print("Output", result)