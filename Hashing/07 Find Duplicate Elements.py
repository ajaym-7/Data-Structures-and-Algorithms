# Find Duplicate Elements

class Solution:
    def solution1(self, arr : list[int]) -> list[int]:
        freq = {}
        ans = set()
        for num in arr:
            freq[num] = freq.get(num, 0) + 1
            if freq[num] > 1:
                ans.add(num)
        return sorted(list(ans))

    def solution2(self, arr : list[int]) -> list[int]:
        distinct = set()
        ans = set()

        for num in arr:
            if num in distinct:
                ans.add(num)
            distinct.add(num)
        return list(ans)
        
    

if __name__ == "__main__":
    sol = Solution()

    arr = [1, 2, 3, 2, 4, 5, 1, 6, 3, 3, 3]
    res1 = sol.solution1(arr)
    res2 = sol.solution2(arr)
    print(res1)