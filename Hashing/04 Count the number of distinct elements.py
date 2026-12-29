# Count the number of distinct elements

class Solution:
    def countUnique(self, nums: list) -> list:
        setA = set()

        for num in nums:
            if num in setA:
                continue
            setA.add(num)
        return len(setA)


if __name__ == "__main__":
    sol = Solution()

    nums = [ 1,2,2,3,3,4,5,5,5] #op = 5

    result = sol.countUnique(nums)

    print("Input", nums)
    print("Output", result)