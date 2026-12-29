# Find the first non-repeating element

class Solution:

    def freq(self, nums: list) -> dict:
        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1
        return count


    def firstNonRepeating(self, nums: list) -> int:

        count = self.freq(nums)

        for num in nums:
            if count[num] == 1:
                return num
        return -1



if __name__ == "__main__":

    nums = [ 1, 1, 3, 4, 2, 3, 3] # op = 4
    sol = Solution()
    result = sol.firstNonRepeating(nums)

    print("Input", nums)
    print("Output", result)