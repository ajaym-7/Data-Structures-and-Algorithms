# Check if an Array Contains a Pair With Given Sum

class Sol:
    def checkPair(self, nums: list[int], target: int) -> bool:
        seen = nums.copy()
        for num in nums:
            remaining = abs(target - num)
            if remaining in seen:
                return True
            
        return False

if __name__ == "__main__":
    sol = Sol()

    nums =  [10, 2]
    target = 17
    res = sol.checkPair(nums, target)
    print(res)