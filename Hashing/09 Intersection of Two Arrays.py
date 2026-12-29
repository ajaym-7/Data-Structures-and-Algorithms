# Intersection of Two Arrays

class Solution:
    def commonElements(self, arr1 : list[int], arr2 : list[int]) -> list[int]:
        set1 = set(arr1)
        set2 = set(arr2)
        ans = []
        for num in set1:
            if num in set2:
                ans.append(num)
        return ans
        pass

if __name__ == "__main__":
    sol = Solution()

    arr1 = [1, 2, 2, 3, 4, 5]
    arr2 = [5, 2, 2, 4, 6]
    res = sol.commonElements(arr1, arr2)
    print(res)